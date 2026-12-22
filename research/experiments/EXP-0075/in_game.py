r"""EXP-0075: the held whites, a win quote and an ending with WHITE FLASH OFF and ON.

Run from the repository root (each opens one silent Mednafen window):

    ./invenv.sh python research/experiments/EXP-0075/in_game.py move OUT STATE
    ./invenv.sh python research/experiments/EXP-0075/in_game.py quote OUT MOVE 0|1
    ./invenv.sh python research/experiments/EXP-0075/in_game.py rogue OUT STATE
    ./invenv.sh python research/experiments/EXP-0075/in_game.py ending OUT CAMMY

STATE is a save of a fight on the `flash_switch_v4` image with Gouki in
control (``play_check.py`` keeps them). ``move`` puts the opponent beside him
at super level 3, presses the move's inputs (this needs the window in front
for a few seconds) until his file's type 0 start (``START``) is logged, and
keeps the state saved just after the inputs as ``OUT/move.mcs``. It then
replays that one state four times: OFF and ON, with the opponent surviving or
finished. ``quote`` replays it with the opponents' vitality at 0 to the next
fight, with the setting given (1 = OFF).

``rogue`` takes STATE's CPU team, Chun-Li and Rogue: it knocks Chun-Li out so
that Rogue comes in, then writes the state words that start Rogue's copy of
the move and, near its end, those of a held opponent (copied from Gouki's own
move), so the game's code deals the damage. ``ending`` wins every fight from
CAMMY, a state of Cammy's first fight as the first pick, and replays her
ending OFF and ON: only her ending has a flash. Frames count from the move's start
(``move``, ``rogue``, ``ending``) or from the load (``quote``). OUT is an ignored path.
"""

from __future__ import annotations

import contextlib
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from tools.mednafen.agent import Agent, AgentError
from tools.mednafen.home import QUIET_HOME, apply_settings
from tools.mednafen.hotkeys import activate, frontmost_pid, osascript
from tools.mednafen.replay_state import BINARY

IMAGE = Path("build/regression/flash_switch_v4")
SETTING, LEVEL = 0x0601E371, 0x060F4214
TYPE, ENABLE, COLOUR = 0x060F5412, 0x060F53FC, 0x060F5408
MY_X, THEIR_X, VITALITY = 0x060F400E, 0x060F440E, (0x060F4610, 0x060F4E10)
START = "06043EAE"  # the write in type 0's starter
STARTS = {START: "0", "06043EC0": "2", "06043ED8": "4", "06043FAA": "20"}
PLAYER, ROGUE = 0x060F4000, 0x060F4400  # the two active fighters' blocks
OWN, STATES, HP = 0x53, 0x04, 0x210  # character (slot x 2), state words, vitality
# A held opponent's bytes, by offset in the block (read during Gouki's move).
HELD = {
    0x04: "0002000800000008",
    0x60: "2200",
    0x64: "0000",
    0x74: "000500000000",
    0x7C: "00008040",
    0x80: "30408000",
    0xA0: "342a",
    0xA4: "00",
    0xD4: "0400",
}
ENDING, CAMMY = 0x060F511A, 0x11  # the ending's slot, set as it begins
BEFORE_FLASH = 2310  # frames of her ending before the first flash (2347)
KEYS = {"x": ("s", 22), "right": ("l", 15), "a": ("k", 14), "z": ("o", 18)}
INPUT = ("x", "x", "right", "a", "z")


def start(out: Path) -> tuple[subprocess.Popen[bytes], Agent]:
    home, directory = out / "home", (out / "agent").resolve()
    (home / "sav").mkdir(parents=True)
    directory.mkdir()
    shutil.copyfile(QUIET_HOME / "mednafen.cfg", home / "mednafen.cfg")
    (home / "firmware").symlink_to(Path("local/mednafen/firmware").resolve())
    pad = {
        f"ss.input.port1.gamepad.{k}": f"keyboard 0x0 {c}" for k, (_, c) in KEYS.items()
    }
    apply_settings(home / "mednafen.cfg", {"ss.cart": "extram4", **pad})
    env = {
        **os.environ,
        "MEDNAFEN_HOME": str(home.resolve()),
        "MEDNAFEN_AGENT_DIR": str(directory),
    }
    with (out / "mednafen.log").open("wb") as log:
        game = subprocess.Popen(
            [str(BINARY), str(next(IMAGE.rglob("*.cue")))],
            env=env,
            stdout=log,
            stderr=log,
        )
    agent = Agent(directory, timeout=20.0)
    for _ in range(60):
        try:
            agent.status()
            time.sleep(1)
            return game, agent
        except AgentError:
            time.sleep(0.5)
    game.terminate()
    raise SystemExit("Mednafen did not answer")


def word(agent: Agent, address: int) -> int:
    return int.from_bytes(agent.bus_read(address, 2), "big")


def step(agent: Agent, count: int) -> None:
    agent.frames(count)
    agent.wait_halted(20)


def load(agent: Agent, state: Path, setting: int) -> None:
    agent.run()  # the agent loads only while running
    agent.loadstate(state)
    agent.pause()
    agent.bus_write(SETTING, bytes([setting]))
    agent.clear_events()


def starts(agent: Agent) -> list[tuple[int, str]]:
    """(frame, type) of every flash started since the last load."""
    found = re.findall(r"frame=(\d+) .*? PC=(\w+)", "\n".join(agent.events()))
    return [(int(f), STARTS[pc]) for f, pc in found if pc in STARTS]


def land(game: subprocess.Popen[bytes], agent: Agent, state: Path, kept: Path) -> None:
    keys = "".join(
        f'key down "{KEYS[k][0]}"\ndelay 0.05\nkey up "{KEYS[k][0]}"\ndelay 0.04\n'
        for k in INPUT
    )
    for _ in range(12):
        load(agent, state, 1)
        step(agent, 40)
        agent.bus_write(LEVEL, b"\x03")
        beside = word(agent, MY_X) + 0x48
        agent.bus_write(THEIR_X, beside.to_bytes(2, "big"))
        activate(game.pid)
        time.sleep(0.3)
        agent.run()
        osascript(f'tell application "System Events"\n{keys}end tell')
        kept.unlink(missing_ok=True)
        agent.savestate(kept)
        agent.pause()
        step(agent, 130)
        if any(kind == "0" for _, kind in starts(agent)):
            return
    raise SystemExit("the move never landed")


def watch(agent: Agent, out: Path, name: str, victim: int, held: bool = False) -> None:
    """Print each change in the flash and the victim's vitality for 90 frames."""
    for _ in range(3000):
        if starts(agent):
            break
        step(agent, 1)
    else:
        raise SystemExit(f"{name}: no flash started")
    base, last = starts(agent)[0][0], None
    print(name)
    for i in range(90):
        if held and i == 55:
            for offset, value in HELD.items():
                agent.bus_write(PLAYER + offset, bytes.fromhex(value))
        frame = int(agent.status()["frame"]) - base
        shown = word(agent, COLOUR) if word(agent, ENABLE) else None
        now = (word(agent, TYPE), shown, word(agent, victim))
        if now != last:
            colour = "off" if shown is None else f"{shown:04X}"
            print(f"  {frame}: type {now[0]}, {colour}, vitality {now[2]}")
        last = now
        if i % 6 == 0 or i < 6:
            agent.screenshot(out / f"{name.replace(', ', '_')}_{frame:03d}.png")
        step(agent, 1)
    print("  starts", [(f - base, kind) for f, kind in starts(agent)], flush=True)


def move(out: Path, state: Path) -> None:
    game, agent = start(out)
    kept, previous = (out / "move.mcs").resolve(), frontmost_pid()
    try:
        agent.bpmode("log")
        agent.breakpoints("write", [f"{TYPE:08X}-{TYPE + 1:08X}"])
        land(game, agent, state, kept)
        with contextlib.suppress(RuntimeError):  # that program may have closed
            activate(previous)
        for name, setting, vitality in (
            ("OFF, survives", 1, 0x90),
            ("ON, survives", 0, 0x90),
            ("OFF, finished", 1, 0x1F),
            ("ON, finished", 0, 0x1F),
        ):
            load(agent, kept, setting)
            agent.bus_write(VITALITY[0], vitality.to_bytes(2, "big"))
            watch(agent, out, name, VITALITY[0])
    finally:
        game.terminate()
        game.wait(20)


def quote(out: Path, state: Path, setting: int) -> None:
    game, agent = start(out)
    try:
        agent.bpmode("log")
        agent.breakpoints("write", [f"{TYPE:08X}-{TYPE + 1:08X}"])
        load(agent, state, setting)
        base = int(agent.status()["frame"])
        seen = 0
        for done in range(15, 1636, 15):
            for address in VITALITY:
                agent.bus_write(address, b"\0\0")
            step(agent, 15)
            agent.screenshot(out / f"f{done:05d}.png")
            for frame, kind in starts(agent)[seen:]:
                print(f"{frame - base}: type {kind} started", flush=True)
            seen = len(starts(agent))
    finally:
        game.terminate()
        game.wait(20)


def rogue(out: Path, state: Path) -> None:
    game, agent = start(out)
    kept = (out / "rogue.mcs").resolve()
    standing = bytes.fromhex("00020000")
    try:
        agent.bpmode("log")
        agent.breakpoints("write", [f"{TYPE:08X}-{TYPE + 1:08X}"])
        load(agent, state, 1)
        for _ in range(400):
            agent.bus_write(PLAYER + HP, b"\0\x90")
            if agent.bus_read(ROGUE + OWN, 1) != b"\x06":
                agent.bus_write(ROGUE + HP, b"\0\0")
            elif agent.bus_read(ROGUE + STATES, 4) == standing:
                break
            step(agent, 5)
        else:
            raise SystemExit("Rogue never came in")
        agent.bus_write(ROGUE + HP, b"\0\x90")
        agent.run()
        agent.savestate(kept)
        agent.pause()
        for name, setting, vitality in (
            ("OFF, survives", 1, 0x90),
            ("ON, survives", 0, 0x90),
            ("OFF, finished", 1, 0x08),
            ("ON, finished", 0, 0x08),
        ):
            load(agent, kept, setting)
            beside = (word(agent, ROGUE + 0x0E) - 0x48) & 0xFFFF
            agent.bus_write(PLAYER + 0x0E, beside.to_bytes(2, "big"))
            agent.bus_write(PLAYER + HP, vitality.to_bytes(2, "big"))
            # her super 8 (`0xBD72`), its first timer, and the super state
            agent.bus_write(ROGUE + 0xD4, b"\x08")
            agent.bus_write(ROGUE + 0x4E, b"\0\x10")
            agent.bus_write(ROGUE + 0x85, b"\x0a")
            agent.bus_write(ROGUE + STATES + 2, b"\0\4\0\0")
            watch(agent, out, name, PLAYER + HP, held=True)
    finally:
        game.terminate()
        game.wait(20)


def ending(out: Path, state: Path) -> None:
    game, agent = start(out)
    kept = (out / "ending.mcs").resolve()
    try:
        agent.bpmode("log")
        agent.breakpoints("write", [f"{TYPE:08X}-{TYPE + 1:08X}"])
        load(agent, state, 1)
        for done in range(0, 20000, 30):
            if agent.bus_read(ENDING, 1)[0] == CAMMY:
                break
            for address in VITALITY:
                agent.bus_write(address, b"\0\0")
            step(agent, 30)
            if done % 600 == 0:
                agent.screenshot(out / f"f{done:05d}.png")
        else:
            raise SystemExit("Cammy's ending never began")
        print("ending after", done, "frames", flush=True)
        agent.run()
        agent.savestate(kept)
        agent.pause()
        for name, setting in (("OFF", 1), ("ON", 0)):
            load(agent, kept, setting)
            for _ in range(BEFORE_FLASH // 30):
                step(agent, 30)
            watch(agent, out, name, VITALITY[0])
    finally:
        game.terminate()
        game.wait(20)


if __name__ == "__main__":
    OUT = Path(sys.argv[2])
    OUT.mkdir(parents=True, exist_ok=False)
    if sys.argv[1] == "move":
        move(OUT, Path(sys.argv[3]))
    elif sys.argv[1] == "rogue":
        rogue(OUT, Path(sys.argv[3]))
    elif sys.argv[1] == "ending":
        ending(OUT, Path(sys.argv[3]))
    else:
        quote(OUT, Path(sys.argv[3]), int(sys.argv[4]))
