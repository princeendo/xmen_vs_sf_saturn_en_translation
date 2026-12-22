from __future__ import annotations

import pytest

from tools.disc import name_toggle
from tools.disc.flash_option import ENGINE, SETTING, SITES, check, routine
from tools.sh2.asm import Assembler
from tools.sh2.disasm import decode
from tools.sh2.run import Machine

ORIGIN, THEN = 0x002FFE00, 0x002FF900


def machine(setting: int) -> Machine:
    """The sites as the game loads them, the setting, and ``rts`` at ``THEN``."""
    regions = {
        ORIGIN: bytearray(routine(ORIGIN, THEN)),
        THEN: bytearray(b"\x00\x0b\x00\x09"),
        SETTING - 1: bytearray([0, setting]),
    }
    for site, (before, on, _off, after) in SITES.items():
        words = (before, on, after)
        regions[site - 2] = bytearray(b"".join(w.to_bytes(2, "big") for w in words))
    return Machine(regions)


def site_words(m: Machine) -> dict[int, int]:
    return {site: m.load(site, 2) for site in SITES}


def test_flashes_on_writes_nothing() -> None:
    m = machine(0)
    m.call(ORIGIN)
    assert m.writes == []


def test_off_changes_every_site_once_and_on_restores_it() -> None:
    m = machine(1)
    m.call(ORIGIN)
    assert site_words(m) == {site: words[2] for site, words in SITES.items()}
    assert len(m.writes) == len(SITES)
    m.call(ORIGIN)
    assert len(m.writes) == len(SITES)  # nothing left to change
    m.store(SETTING, 1, 0)
    m.call(ORIGIN)
    assert site_words(m) == {site: words[1] for site, words in SITES.items()}


@pytest.mark.parametrize("offset", [-2, 0, 2])
def test_a_site_another_module_replaced_is_left_alone(offset: int) -> None:
    for site in SITES:
        m = machine(1)
        m.store(site + offset, 2, 0x1234)
        before = m.load(site, 2)
        m.writes.clear()
        m.call(ORIGIN)
        assert m.load(site, 2) == before
        assert len(m.writes) == len(SITES) - 1


def test_the_routine_jumps_to_the_names_routine_and_keeps_pr() -> None:
    m = machine(0)
    m.regions[THEN][:] = b"\xe0\x07\x00\x09"  # mov #7,r0 / nop, then no memory
    with pytest.raises(ValueError, match="no memory at 0x2ff904"):
        m.call(ORIGIN)
    assert m.r[0] == 7 and m.r[15] == 0x7F000400


def game_code() -> dict[int, bytes]:
    """The sites and type 2's starter as `EXP-0075` read them (``0604 xxxx`` is
    a call's address), written out here so that ``SITES`` is checked."""
    words = {
        0x0604409A: "360C 6065 9151",
        0x060530A8: "0604 3EA0 9010",
        0x0605386A: "0604 3EA0 904F",
        0x060539D0: "0604 3EA0 909D",
        0x06053AE4: "0604 3EA0 9013",
        0x0605D8AC: "0604 3EA0 9043",
        0x0605D8E2: "0604 3EA0 9028",
        0x060D4300: "0604 3EA0 900D",
        0x06043EBC: "90B9 E102 0B15",
    }
    return {address: bytes.fromhex(text) for address, text in words.items()}


def test_the_sites_are_the_games_own_code() -> None:
    check(game_code())


@pytest.mark.parametrize("address", game_code())
def test_a_build_from_other_code_is_refused(address: int) -> None:
    code = game_code()
    code[address] = code[address][:-1] + b"\xff"
    with pytest.raises(ValueError, match="flash site"):
        check(code)
    del code[address]
    with pytest.raises(ValueError, match="flash site"):
        check(code)


def test_off_calls_the_checked_starter() -> None:
    calls = {w[2] for site, w in SITES.items() if w[0] == ENGINE}
    assert {ENGINE << 16 | low for low in calls} == {0x06043EBC}
    assert SITES[0x0604409C][2] == 0xE000  # mov #0,r0


def test_the_new_instruction_forms_decode_back() -> None:
    code = routine(0x002FFC64, 0x002FF900)
    text = [decode(code, 0, i)[1] for i in range(0, len(code), 2)]
    loads = [x for x in text if x.startswith("mov.w @r8+,")]
    assert loads == [f"mov.w @r8+,r{n}" for n in (4, 6, 7, 5)]
    assert text[text.index("jmp @r0") + 1] == "nop"


def test_the_setting_is_its_own_byte_in_the_saved_block() -> None:
    assert SETTING == 0x0601E371  # EXP-0075: no other user found
    assert 0x0601E350 <= SETTING <= 0x0601E417
    used = {name_toggle.SETTING, name_toggle.FLAG, name_toggle.GAUGE}
    assert SETTING not in used


def test_the_interpreter_refuses_what_it_does_not_know() -> None:
    a = Assembler(0x1000)
    a.trapa(48)
    with pytest.raises(ValueError, match="unhandled instruction C330"):
        Machine({0x1000: bytearray(a.assemble())}).call(0x1000)
