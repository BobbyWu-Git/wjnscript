"""Optional comparison input only. Does not execute the downloaded text."""
import hashlib
from pathlib import Path
from urllib.request import urlopen

URL = ("https://raw.githubusercontent.com/JuliusBrussee/caveman/"
       "c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md")
EXPECTED = "c056151d372213456186a6abbd20480215051888c97908e7f54046f59ad087e9"

if __name__ == "__main__":
    dest = Path(__file__).resolve().parent / "scratch" / "SKILL.md"
    with urlopen(URL, timeout=30) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != EXPECTED:
        raise SystemExit("Unexpected upstream revision")
    dest.parent.mkdir(exist_ok=True)
    with dest.open("xb") as stream:
        stream.write(data)
    print("Verified scratch/SKILL.md")
