"""An Options row that turns the full-screen white flashes off (`OPT-001`).

The game draws its flashes with one effect engine in ``MMPACK.PCA``
(`EXP-0075`): a type (``0x060F5412``), a timer (``0x060F540C``) and, each
frame, the type's handler (``0x06044006``).

* **Type 0** is a solid white screen, started by ``0x06043EA0``. Six places in
  ``MMPACK.PCA`` and one in the endings (``MCED.SHP``) start it for 4 frames.
  Two fighter files start it too, Gouki's (``MC0F.SHP``, the Shun Goku Satsu)
  and Rogue's (``MC03.SHP``), and hold it for 64 frames of their move.
* **Types 2-10 and 20** read on or off, and a colour, per frame from a table,
  at ``0x0604409C``: the hit flashes, the K.O. flash and a 16-frame strobe.
* **Types 16, 18 and 22** look like the super moves' moving backgrounds (SUPPORTED);
  not changed.

With the setting on (0, the default and what existing saves hold) every byte
is the game's own. With it off, a routine called each V-blank changes eight
instructions or call targets (``SITES``):

* the table's "on" word is read as 0, so no table type shows;
* the seven 4-frame starts call type 2's starter (``0x06043EBC``), a table
  type, so nothing shows and the callers' own timer is kept.

The fighter files are not changed, so those moves keep their white screen.
Each site is written only while the words around it are the site's own, as
`tools.disc.name_toggle` does, since other modules replace that code at times.
"""

from __future__ import annotations

from collections.abc import Mapping

from tools.sh2.asm import Assembler

SETTING = 0x0601E371  # in the saved settings block; no other user found (EXP-0075)
LABEL, VALUES = "WHITE FLASH", ("ON", "OFF")
SOLID, STROBE = 0x3EA0, 0x3EBC  # low words of the type 0 and type 2 starters
ENGINE = 0x0604
# address -> the word before, the word with flashes on, with them off, after
SITES = {
    0x0604409C: (0x360C, 0x6065, 0xE000, 0x9151),  # mov.w @r6+,r0 / mov #0,r0
    0x060530AA: (ENGINE, SOLID, STROBE, 0x9010),
    0x0605386C: (ENGINE, SOLID, STROBE, 0x904F),
    0x060539D2: (ENGINE, SOLID, STROBE, 0x909D),
    0x06053AE6: (ENGINE, SOLID, STROBE, 0x9013),
    0x0605D8AE: (ENGINE, SOLID, STROBE, 0x9043),
    0x0605D8E4: (ENGINE, SOLID, STROBE, 0x9028),
    0x060D4302: (ENGINE, SOLID, STROBE, 0x900D),  # MCED.SHP, at 0x060D2000
}


MCED_BASE = 0x060D2000  # where the game loads MCED.SHP
STROBE_CODE = "90B9 E102 0B15"  # type 2's starter: type = 2


def check(regions: Mapping[int, bytes]) -> None:
    """Raise unless the game's decoded code, by load address, holds every site
    as ``SITES`` gives it, and type 2's starter where the off words lead."""
    expected = {a - 2: (w[0], w[1], w[3]) for a, w in SITES.items()}
    wanted = {a: b"".join(w.to_bytes(2, "big") for w in v) for a, v in expected.items()}
    wanted[ENGINE << 16 | STROBE] = bytes.fromhex(STROBE_CODE)
    for address, words in wanted.items():
        found = [
            data[address - base : address - base + len(words)]
            for base, data in regions.items()
            if base <= address < base + len(data)
        ]
        if found != [words]:
            raise ValueError(f"flash site {address:#x}: {found} is not {words!r}")


def routine(origin: int, then: int) -> bytes:
    """The V-blank-in routine at ``origin``; it ends by jumping to ``then``."""
    a = Assembler(origin)
    a.mov_l_label("setting", 1)
    a.mov_b_load(1, 2)  # r2: the setting (0 = flashes on)
    a.mov_l_label("sites", 8)
    a.mov_imm(len(SITES), 3)
    a.label("site")
    a.mov_l_load(8, 9, post=True)  # the site
    for register in (4, 6, 7, 5):  # before, on, off, after
        a.mov_w_load(8, register, post=True)
    a.tst(2, 2)
    a.branch("bt", "chosen")
    a.mov(6, 0)
    a.mov(7, 6)
    a.mov(0, 7)
    a.label("chosen")  # r6: the word to write, r7: the one it replaces
    a.mov(9, 10)
    a.add_imm(-2, 10)
    a.mov_w_load(10, 0)
    a.cmp_eq(0, 4)
    a.branch("bf", "next")
    a.mov_w_r0_disp(4, 10)
    a.cmp_eq(0, 5)
    a.branch("bf", "next")
    a.mov_w_load(9, 0)
    a.cmp_eq(0, 7)
    a.branch("bf", "next")
    a.mov_w_store(6, 9)
    a.label("next")
    a.dt(3)
    a.branch("bf", "site")
    a.mov_l_label("then", 0)
    a.jmp(0)
    a.nop()
    a.align4()
    for name, value in (("setting", SETTING), ("sites", "table"), ("then", then)):
        a.label(name)
        a.long(value)
    a.label("table")
    for site, words in SITES.items():
        a.long(site)
        for word in words:
            a.word(word)
    return a.assemble()
