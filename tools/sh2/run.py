"""Run short SH-2 routines on a plain memory image, for tests without an emulator.

It covers the instructions the builds' own routines use and those of the
game's flash engine (`EXP-0075`); any other instruction stops with an error.
``trapa #62`` (call the long that follows) and ``trapa #63`` (return) are the
game's calling convention, as its code uses them, and are done here directly.
It has no timing, cache or interrupts: it shows what a routine computes, not
that the console runs it.
"""

from __future__ import annotations

from collections.abc import Mapping

STOP = 0xFFFFFFFE  # the return address that ends a run
STACK = 0x7F000000


def _s8(value: int) -> int:
    return value - 0x100 if value & 0x80 else value


class Machine:
    """``regions`` maps a start address to its bytes; they are changed in place."""

    def __init__(self, regions: Mapping[int, bytearray]) -> None:
        self.regions = {**regions, STACK: bytearray(0x400), 0x7E000000: bytearray(64)}
        self.r = [0] * 16
        self.r[15] = STACK + 0x400
        self.gbr, self.pr, self.t = 0x7E000000, STOP, 0
        self.writes: list[tuple[int, int, int]] = []  # address, size, value

    def _find(self, address: int, size: int) -> tuple[bytearray, int]:
        if address % size:
            raise ValueError(f"unaligned {size}-byte access at {address:#x}")
        for start, data in self.regions.items():
            if start <= address and address + size <= start + len(data):
                return data, address - start
        raise ValueError(f"no memory at {address:#x}")

    def load(self, address: int, size: int) -> int:
        data, at = self._find(address & 0xFFFFFFFF, size)
        return int.from_bytes(data[at : at + size], "big")

    def store(self, address: int, size: int, value: int) -> None:
        address &= 0xFFFFFFFF
        data, at = self._find(address, size)
        value &= (1 << 8 * size) - 1
        data[at : at + size] = value.to_bytes(size, "big")
        if address < 0x7E000000:
            self.writes.append((address, size, value))

    def _signed(self, address: int, size: int) -> int:
        sign = 1 << 8 * size - 1
        return ((self.load(address, size) ^ sign) - sign) & 0xFFFFFFFF

    def call(self, address: int, limit: int = 100_000) -> None:
        """Run from ``address`` until the routine returns to its caller."""
        self.pr = STOP
        pc = address
        for _ in range(limit):
            if pc == STOP:
                return
            pc = self._step(pc)
        raise RuntimeError(f"still running at {pc:#x} after {limit} instructions")

    def _slot(self, pc: int, target: int) -> int:
        """Run the delay slot at ``pc`` + 2, then go to ``target``."""
        if self._step(pc + 2) != pc + 4:
            raise ValueError(f"a branch in the delay slot at {pc + 2:#x}")
        return target & 0xFFFFFFFF

    def _step(self, pc: int) -> int:
        w = self.load(pc, 2)
        r = self.r
        top, n, m, low = w >> 12, w >> 8 & 15, w >> 4 & 15, w & 15
        imm = w & 0xFF
        size = 1 << (low & 3)
        if w == 0x0009:  # nop
            pass
        elif w == 0x000B:  # rts
            return self._slot(pc, self.pr)
        elif top == 0xE:  # mov #imm,rn
            r[n] = _s8(imm) & 0xFFFFFFFF
        elif top == 0x7:  # add #imm,rn
            r[n] = (r[n] + _s8(imm)) & 0xFFFFFFFF
        elif top == 0xD:  # mov.l @(disp,pc),rn
            r[n] = self.load((pc & ~3) + 4 + 4 * imm, 4)
        elif top == 0x9:  # mov.w @(disp,pc),rn
            r[n] = self._signed(pc + 4 + 2 * imm, 2)
        elif top == 0x6 and low < 7 and low != 3:  # mov @rm(+),rn
            r[n] = self._signed(r[m], size)
            if low & 4 and n != m:
                r[m] = (r[m] + size) & 0xFFFFFFFF
        elif top == 0x6 and low == 3:  # mov rm,rn
            r[n] = r[m]
        elif top == 0x2 and low < 3:  # mov rm,@rn
            self.store(r[n], size, r[m])
        elif top == 0x0 and low in (4, 5, 6):  # mov rm,@(r0,rn)
            self.store(r[0] + r[n], size, r[m])
        elif top == 0x0 and low in (12, 13, 14):  # mov @(r0,rm),rn
            r[n] = self._signed(r[0] + r[m], size)
        elif w >> 8 == 0x85:  # mov.w @(disp,rm),r0
            r[0] = self._signed(r[m] + 2 * low, 2)
        elif w >> 8 == 0xC1:  # mov.w r0,@(disp,gbr)
            self.store(self.gbr + 2 * imm, 2, r[0])
        elif w >> 8 == 0xC5:  # mov.w @(disp,gbr),r0
            r[0] = self._signed(self.gbr + 2 * imm, 2)
        elif top == 0x3 and low == 0xC:  # add rm,rn
            r[n] = (r[n] + r[m]) & 0xFFFFFFFF
        elif top == 0x3 and low == 0x0:  # cmp/eq rm,rn
            self.t = int(r[n] == r[m])
        elif top == 0x3 and low == 0xA:  # subc rm,rn
            value = r[n] - r[m] - self.t
            r[n], self.t = value & 0xFFFFFFFF, int(value < 0)
        elif top == 0x2 and low == 0x8:  # tst rm,rn
            self.t = int(not r[n] & r[m])
        elif w & 0xF0FF == 0x4008:  # shll2 rn
            r[n] = r[n] << 2 & 0xFFFFFFFF
        elif w & 0xF0FF == 0x4010:  # dt rn
            r[n] = (r[n] - 1) & 0xFFFFFFFF
            self.t = int(r[n] == 0)
        elif w & 0xF0FF == 0x402B:  # jmp @rn
            return self._slot(pc, r[n])
        elif w >> 8 in (0x89, 0x8B):  # bt, bf
            if self.t == (w >> 8 == 0x89):
                return pc + 4 + 2 * _s8(imm)
        elif w == 0xC33E:  # trapa #62: call the long that follows
            r[15] -= 4
            self.store(r[15], 4, pc + 6)
            return self.load(pc + 2, 2) << 16 | self.load(pc + 4, 2)
        elif w == 0xC33F:  # trapa #63: return
            if r[15] == STACK + 0x400:
                return STOP
            back = self.load(r[15], 4)
            r[15] += 4
            return back
        else:
            raise ValueError(f"unhandled instruction {w:04X} at {pc:#x}")
        return pc + 2
