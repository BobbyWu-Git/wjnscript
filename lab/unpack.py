"""Check and open the packed records of rounds 9 and 10. Standard library only.

    python unpack.py            check both packs, then put every file back in its place
    python unpack.py --check    check only, write nothing
"""
import hashlib
import json
from pathlib import Path
import sys
import tarfile

LAB = Path(__file__).resolve().parent


def members(pack):
    """Every file in the pack, as a path below lab/ and its bytes."""
    home = pack.parent.name
    with tarfile.open(pack, "r:xz") as tar:
        for item in tar:
            parts = item.name.split("/")
            if not item.isfile() or parts[0] != home or any(p in ("", ".", "..") or ":" in p or "\\" in p for p in parts):
                raise SystemExit(f"Refused: {pack.name} holds an unexpected path")
            yield item.name, tar.extractfile(item).read()


def check(pack, wanted):
    """The digest covers every name and every byte."""
    total, digest = 0, hashlib.sha256()
    for name, data in members(pack):
        total += 1
        digest.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    if dict(files=total, sha256=digest.hexdigest()) != wanted:
        raise SystemExit(f"Refused: {pack.parent.name}/{pack.name} does not match packs.json")
    return total


def main(args):
    if args not in ([], ["--check"]):
        raise SystemExit("Usage: python unpack.py [--check]")
    packs = {LAB / name: wanted for name, wanted in json.loads((LAB / "packs.json").read_bytes()).items()}
    for pack, wanted in packs.items():
        print(f"{pack.parent.name}: {check(pack, wanted):,} files, all as recorded")
    if args:
        return
    for pack in packs:
        for name, data in members(pack):
            path = LAB / name
            if path.exists():
                if path.read_bytes() != data:
                    raise SystemExit(f"Refused: {name} is already there and different")
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    print("Opened. Git ignores these files.")


if __name__ == "__main__":
    main(sys.argv[1:])
