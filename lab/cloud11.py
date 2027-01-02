"""Public stand-in for the sender of cloud requests. Saved replies are read, new ones are refused."""
from pathlib import Path


def cloud(tasks, stage, effort="low", group=None):
    missing = [t["id"] for t in tasks if not Path(t["out"]).exists()]
    if missing:
        raise RuntimeError(f"No model calls in the public copy, {len(missing)} replies missing")
