"""Public stand-in for the sender of rounds 27 to 32. Saved replies are read, new ones are refused."""
from pathlib import Path

from guard11 import available, guard, wait_room  # noqa: F401
from r8_data import get, sha

BASE = Path("round12")
MODEL = "gpt-6.3-astra"


def meter(stage, tag, limit=71, charge=False):
    guard(tag)


def local(stage, tag, out, q, limit):
    if not out.exists():
        guard(tag)
    saved = get(out)
    assert saved["prompt"] == sha(q)
    return saved


def group(stage, phase, jobs, limit=71):
    if any(not x["out"].exists() for x in jobs):
        guard(phase)
