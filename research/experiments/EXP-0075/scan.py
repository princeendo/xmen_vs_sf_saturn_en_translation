"""Who refers to the flash engine and to the WHITE FLASH byte (`OPT-001`)?

    ./invenv.sh python research/experiments/EXP-0075/scan.py [EXTRACTED_STATE ...]

Searches the untouched disc for the address of each flash starter, of the
frame step, of the engine's state words and of the settings bytes
``0x0601E36C``-``0x0601E37F``, as big-endian longs. ``MMPACK.PCA`` is searched
decoded, also for ``bsr``/``bra`` to the starters. Every other file is searched
as it is and, where one of the two decoders accepts it, decoded. The files that
no decoder accepts are listed: in those, compressed data would hide a hit.
Each EXTRACTED_STATE is a `tools.memory.mcs_extract` folder; its save state's
hash, its byte at ``0x0601E371`` and its long at ``0x060DDDE4`` (Rogue's spark
call, when her file is at ``0x060D2000``) are printed.
"""

from __future__ import annotations

import contextlib
import json
import sys
from collections import Counter
from pathlib import Path

from tools.disc.build_english import read_file
from tools.disc.prs import decompress_entries, decompress_file, split_header

STARTERS = {
    0x06043EA0: "type 0",
    0x06043EBC: "type 2",
    0x06043ECA: "type 4",
    0x06043EE2: "type 6",
    0x06043EFA: "type 8",
    0x06043F12: "type 10",
    0x06043F2C: "type 16",
    0x06043F5C: "type 18",
    0x06043FA6: "type 20",
    0x06043FB4: "type 22",
    0x06044006: "frame step",
}
STATE = {
    0x060F5412: "type word",
    0x060F540C: "timer",
    0x060F53FC: "enable",
    0x060F5408: "colour",
}
SETTINGS = {a: f"setting {a:#010x}" for a in range(0x0601E36C, 0x0601E380)}
TARGETS = STARTERS | STATE | SETTINGS


def hits(data: bytes) -> list[tuple[int, str]]:
    found = []
    for value, name in TARGETS.items():
        at = data.find(value.to_bytes(4, "big"))
        while at >= 0:
            found.append((at, name))
            at = data.find(value.to_bytes(4, "big"), at + 1)
    return sorted(found)


def main() -> int:
    raw = read_file("MMPACK.PCA;1")
    code, at = decompress_entries(raw)[1], 0
    for dest, size in split_header(raw)[1]:
        part = code[at : at + size]
        at += size
        for offset, name in hits(part):
            print(f"MMPACK.PCA {dest + offset:#010x} {name}")
        for i in range(0, len(part) - 1, 2):
            word = int.from_bytes(part[i : i + 2], "big")
            if word >> 12 in (0xA, 0xB):
                step = (word & 0xFFF) - (0x1000 if word & 0x800 else 0)
                name = STARTERS.get(dest + i + 4 + 2 * step, "")
                if name:
                    print(f"MMPACK.PCA {dest + i:#010x} branch to {name}")
    listing = Path("references/saturn_jp/iso_listing.json").read_text()
    undecoded: Counter[str] = Counter()
    decoded = 0
    for entry in json.loads(listing)["files"]:
        path = entry["path"]
        if path.startswith("MMPACK"):
            continue
        data = read_file(path)
        forms = {"raw": data}
        with contextlib.suppress(ValueError, IndexError):
            forms["decoded"] = decompress_file(data)[0]
        with contextlib.suppress(ValueError, IndexError):
            forms["decoded, entries"] = decompress_entries(data)[1]
        decoded += len(forms) > 1
        if len(forms) == 1:
            undecoded[path.split(";")[0]] += 1
        for form, blob in forms.items():
            for offset, name in hits(blob):
                print(f"{path} ({form}) {offset:#x} {name}")
    print(f"{decoded} other files decoded; {len(undecoded)} searched only as they are:")
    print(" ".join(sorted(undecoded)))
    for folder in map(Path, sys.argv[1:]):
        source = json.loads((folder / "manifest.json").read_text())["input"]
        high = (folder / "wram_h.bin").read_bytes()
        value, spark = high[0x1E371], high[0xDDDE4:0xDDDE8].hex()
        print(f"{source['filename']} {source['sha256']} 0x0601E371 = {value} {spark}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
