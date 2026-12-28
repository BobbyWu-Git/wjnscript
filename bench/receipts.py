"""Recount reader-side client totals for the early saved experiments."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def count(record):
    suite, reader, name = record["suite"], record["model"], record["program"]
    prefix = {"Sol": "gpt-6.2-sol", "Astra": "gpt-6.3-astra", "Haiku": "claude-haiku-5-5"}[reader]
    if suite == "R1":
        arms = ["english", "draft" if name == "Short" else name.lower()]
        pattern, n = prefix + "-{}-*.json", 4
    elif suite == "R2":
        arms = ["english", name]
        pattern, n = reader + "-{}-*.json", 6
    elif suite == "R3-cued":
        arms = ["full", "fold"]
        pattern, n = reader + "-??-{}.json", 10
    else:
        raise ValueError(suite)
    result = {}
    for arm, label in zip(arms, ("full", "short")):
        paths = list((ROOT / record["replies"]).glob(pattern.format(arm)))
        if len(paths) != n:
            raise ValueError(f"Expected {n} receipts for {reader} {arm}, got {len(paths)}")
        total = 0
        for path in paths:
            u = json.loads(path.read_bytes())["usage"]
            # For Sol and Astra cached input is already included in input_tokens.
            total += u["input_tokens"] + u["output_tokens"]
            if reader == "Haiku":
                total += u["cache_read_input_tokens"] + u["cache_creation_input_tokens"]
        result[label] = total
    return result


if __name__ == "__main__":
    for path in sorted((ROOT / "results").glob("*.json")):
        record = json.loads(path.read_bytes())
        if record["who"] == "Bobby Wu" and record["suite"] in ("R1", "R2", "R3-cued"):
            if count(record) != record["tokens"]:
                raise SystemExit(f"Count mismatch in {path.name}")
            print(path.stem, record["tokens"])
