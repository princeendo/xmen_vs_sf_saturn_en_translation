"""Run the game's own flash engine offline, with WHITE FLASH on and off (`OPT-001`).

    ./invenv.sh python research/experiments/EXP-0075/engine.py BUILT_FILES

BUILT_FILES is `build_english`'s output folder with ``--flash-switch``. Each
case places the decoded ``MMPACK.PCA``, ``MCED.SHP``, ``MC0F.SHP`` and
``MC03.SHP`` where the game loads them, runs one start of a flash (the game's
own instructions) and then, each frame, the V-blank routine and the engine's
frame step (``0x06044006``) in `tools.sh2.run`. It prints the frames on which
the engine asks for a full-screen colour (``0x060F53FC`` non-zero) and any
colour word (``0x060F5408``) other than white, and fails when a case differs
from its prediction:

* setting on: the same frames as the untouched ``MMPACK.PCA``;
* setting off: none, but the same frames for the two fighter files' starts;
* either way the timer (``0x060F540C``) runs as in the untouched file, since the
  callers wait for it.

A second table starts another flash at frame 20 of a held one, to show what
a hit, the K.O. or type 2 would do to it; it has no prediction.

It shows what the code computes. It does not show the screen.
"""

from __future__ import annotations

import sys
from pathlib import Path

from tools.disc.build_english import read_file
from tools.disc.flash_option import SETTING
from tools.disc.prs import decompress_entries, decompress_file, split_header
from tools.sh2.run import STOP, Machine

STEP = 0x06044006
HOOK = 0x06014958
# Fighter files load at several bases (Rogue's was at MCED's in five states).
MCED, FIRST, SECOND = 0x060D2000, 0x0024D000, 0x060B0000
R11 = 0x060F8000
SHARED = (0x060530A6, 0x06053868, 0x060539CE, 0x06053AE2, 0x0605D8AA, 0x0605D8E0)
TABLE = {
    "type 2, strobe": 0x06043EBC,
    "type 4, hit": 0x06043ECA,
    "type 6, hit": 0x06043EE2,
    "type 8, hit": 0x06043EFA,
    "type 10, hit": 0x06043F12,
    "type 20, K.O.": 0x06043FA6,
}
# start, and the write the move makes each frame while its screen lasts: timer = 2.
# Only that write is run, not the move (hit sparks, its own countdown), and HOLD
# is the count the move loads (``mov #64`` at MC0F 0x8EDA), read, not computed.
HELD = {
    "Gouki, MC0F (Shun Goku Satsu)": (FIRST + 0x8EE4, FIRST + 0x8F90),
    "Rogue, MC03": (SECOND + 0xBDB4, SECOND + 0xBE56),
}
HOLD = 64
Run = tuple[list[tuple[int, int]], list[int]]  # (frame, colour) shown; the timer


def memory(mmpack: bytes, files: dict[str, bytes], setting: int | None) -> Machine:
    low, high = bytearray(0x100000), bytearray(0x100000)
    decoded, at = decompress_entries(mmpack)[1], 0
    pieces = []
    for dest, size in split_header(mmpack)[1]:
        pieces.append((dest, decoded[at : at + size]))
        at += size
    pieces += [
        (MCED, decompress_file(files["MCED.SHP"])[0]),
        (FIRST, decompress_file(files["MC0F.SHP"])[0]),
        (SECOND, decompress_file(files["MC03.SHP"])[0]),
    ]
    for dest, data in pieces:
        ram, base = (high, 0x06000000) if dest >= 0x06000000 else (low, 0x00200000)
        ram[dest - base : dest - base + len(data)] = data
    m = Machine({0x00200000: low, 0x06000000: high})
    if setting is not None:
        m.store(SETTING, 1, setting)
    m.r[11] = R11
    return m


def run_to(m: Machine, address: int, end: int) -> None:
    pc = address
    while pc != end:
        if pc == STOP:
            raise RuntimeError(f"{address:#x} returned before {end:#x}")
        pc = m._step(pc)


def frames(m: Machine, routine: int | None, start: str, second: int = 0) -> Run:
    kind, _, value = start.partition(":")
    shown, timers = [], []
    for frame in range(140):
        if routine is not None:
            saved = list(m.r)
            m.call(routine)
            m.r = saved
        if frame == 0:
            if kind == "call":  # a caller: call, load timer address, set 4
                run_to(m, int(value, 16), int(value, 16) + 12)
            elif kind == "starter":
                m.call(int(value, 16))
            else:
                run_to(m, HELD[value][0], HELD[value][0] + 6)
        elif kind == "held" and frame <= HOLD:
            m.call(HELD[value][1])
            if second and frame == 20:
                m.call(second)
        m.call(STEP)
        timers.append(m.load(0x060F540C, 2))
        if m.load(0x060F53FC, 2):
            shown.append((frame, m.load(0x060F5408, 2)))
    return shown, timers


def spans(shown: list[tuple[int, int]]) -> str:
    out: list[list[int]] = []
    for f, colour in shown:
        if out and out[-1][1:] == [f - 1, colour]:
            out[-1][1] = f
        else:
            out.append([f, f, colour])
    return (
        ", ".join(
            (f"{a}-{b}" if a != b else str(a)) + (f" ({c:04X})" if c != 0xFFFF else "")
            for a, b, c in out
        )
        or "none"
    )


def main() -> int:
    built = Path(sys.argv[1])
    names = ("MMPACK.PCA", "MCED.SHP", "MC0F.SHP", "MC03.SHP")
    source = {n: read_file(f"{n};1") for n in names}
    ours = {n: (built / n).read_bytes() for n in names}
    code = decompress_entries(ours["MMPACK.PCA"])[1]
    routine = int.from_bytes(code[HOOK - 0x06014000 :][:4], "big")
    cases = {f"shared, {a:#010x}": f"call:{a:x}" for a in SHARED}
    cases["ending, MCED"] = f"call:{MCED + 0x22FE:x}"
    cases |= {name: f"starter:{a:x}" for name, a in TABLE.items()}
    cases |= {name: f"held:{name}" for name in HELD}
    print("| Start | Untouched | WHITE FLASH ON | OFF | As predicted |")
    print("| --- | --- | --- | --- | --- |")
    ok = True
    for name, start in cases.items():
        plain = frames(memory(source["MMPACK.PCA"], source, None), None, start)
        on = frames(memory(ours["MMPACK.PCA"], ours, 0), routine, start)
        off = frames(memory(ours["MMPACK.PCA"], ours, 1), routine, start)
        hidden: Run = plain if name in HELD else ([], plain[1])
        good = bool(plain[0]) and on == plain and off == hidden
        ok &= good
        row = (
            name,
            spans(plain[0]),
            spans(on[0]),
            spans(off[0]),
            "yes" if good else "**no**",
        )
        print("| " + " | ".join(row) + " |")
    print("\n| At frame 20 of Gouki's | Untouched | WHITE FLASH ON | OFF |")
    print("| --- | --- | --- | --- |")
    held = f"held:{next(iter(HELD))}"
    for name, a in {"type 0, a shared start": 0x06043EA0, **TABLE}.items():
        # OFF sends a shared type 0 start to type 2's starter.
        off_start = TABLE["type 2, strobe"] if a == 0x06043EA0 else a
        plain = frames(memory(source["MMPACK.PCA"], source, None), None, held, a)
        on = frames(memory(ours["MMPACK.PCA"], ours, 0), routine, held, a)
        off = frames(memory(ours["MMPACK.PCA"], ours, 1), routine, held, off_start)
        ok &= on == plain
        print(f"| {name} | {spans(plain[0])} | {spans(on[0])} | {spans(off[0])} |")
    print(f"routine at {routine:#010x}; {'all as predicted' if ok else 'MISMATCH'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
