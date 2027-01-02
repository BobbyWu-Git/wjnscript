"""Validate local result records and render their deterministic index."""
import datetime
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "who program version model date suite counter scope grading replies".split()


def validate(r, root=ROOT):
    for key in FIELDS:
        s = r[key]
        if not isinstance(s, str) or not s.strip() or any(c in s for c in "\r\n|<>[]"):
            raise ValueError(key)
    datetime.date.fromisoformat(r["date"])
    path = r["replies"]
    if not re.fullmatch(r"[a-zA-Z0-9_./-]+", path) or Path(path).is_absolute():
        raise ValueError("Use a relative replies path")
    target = (root / path).resolve()
    if not target.is_relative_to(root) or not target.exists() or (target.is_dir() and not any(target.iterdir())):
        raise ValueError("Missing replies")
    if r["scope"] not in ("exchange", "client"):
        raise ValueError("scope")
    n = r["questions"]
    if type(n) is not int or n <= 0:
        raise ValueError("questions")
    for arm in ("full", "short"):
        t, a = r["tokens"][arm], r["right"][arm]
        if type(t) is not int or t < (1 if arm == "full" else 0):
            raise ValueError("tokens")
        if type(a) is not int or not 0 <= a <= n:
            raise ValueError("right")
        if r["cost"] is not None:
            v = r["cost"][arm]
            if type(v) not in (int, float) or not math.isfinite(v) or v < 0:
                raise ValueError("cost")
    if r["cost"] is not None and not re.fullmatch("[a-zA-Z0-9 ._-]+", r["cost"]["unit"]):
        raise ValueError("cost unit")


def pair(d):
    return f"{d['full']:,} → {d['short']:,}"


def render(root=ROOT):
    rows = []
    for p in sorted((root / "results").glob("*.json")):
        try:
            r = json.loads(p.read_bytes())
            validate(r, root)
        except (KeyError, ValueError, TypeError, OverflowError) as e:
            raise ValueError(f"{p.name}: {e}") from e
        t, c = r["tokens"], r["cost"]
        cost = pair(c) + " " + c["unit"] if c else "—"
        row = (f"| [{r['date']}]({p.name}) | {r['who']} | {r['suite']} | "
               f"{r['program']} {r['version']} | {r['model']} | {r['scope']} · {r['counter']} | "
               f"{pair(t)} | {t['short']/t['full']:.2%} | {pair(r['right'])} / {r['questions']} | "
               f"{r['grading']} | {cost} | [data](../{r['replies']}) |")
        rows.append((r["date"], p.name, row))
    if not rows:
        raise ValueError("No results")
    return """# Recorded results

Full → short. Dates identify submissions. Click a date for the record. A dash means cost unknown.
Compare only like suites, counters, scopes and grading methods. [Early client totals](../bench/receipts.py) sum reader receipts.
Exchange counts include instructions, questions, lookups and replies. Client counts also include wrapper overhead.
Round 7 (R7) counts whole jobs. There, full means normal writing without any instruction, and right means jobs done. R7-new is the frozen test. R7-dev and R7-tools came before it. R7-diagnostic and R7-value came after it, on the same jobs.
Round 8 (R8) works the same way. R8-new is the frozen test, R8-diagnostic came after it. These rows count whole jobs. Tokens per handover are on the [Talk page](../talk/README.md#round-8-tokens-per-handover).
Rounds 9 and 10 (R9, R10) count whole jobs too. "new" is the frozen test, "dev" the practice before it, "review" the code reviews. Rows named "without" leave out one part of the method. Their replies are packed, like all later ones, [here is how to open them](../lab/RECORDS.md).
Rounds 30, 31 and 35 (R30, R31, R35) count messages, not jobs. Full means normal writing. Client rows count whole runs. The R35 exchange rows count the rules, the messages written and the messages read, without the questions. Right means questions about the messages in R35, and messages understood in R30 and R31.
See [trials](../docs/trials.md) for controls and [contributing](../CONTRIBUTING.md) to add a row.

| Date | By | Suite | Program | Reader | Count | Tokens | Kept | Right | Grade | Cost | Replies |
|---|---|---|---|---|---|---:|---:|---|---|---|---|
""" + "".join(row + "\n" for _, _, row in sorted(rows, reverse=True))


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write"]):
        raise SystemExit("Usage: python bench/results.py [--write]")
    try:
        table = render()
    except ValueError as e:
        raise SystemExit(str(e))
    if sys.argv[1:]:
        (ROOT / "results/README.md").write_bytes(table.encode())
    print(f"Valid: {len(list((ROOT / 'results').glob('*.json')))} results")
