# WJNscript for coding agents · Rill

Rill is an invented local Python library that cleans sensor labels, assigns time slots, validates levels, generates reports and groups overlapping readings. Its first commit has ten bugs. Each of the next ten commits fixes a single function. The tests are real. The conversation is synthetic.

[All sixty pairs](ALL.md) · [Events](scenario.txt) · [Test history](history.json) · [Signs](SIGNS.md) · [Price ledger](cost.json) · [Checks](audit.json)

## Try the reader offline

From the private project directory with Python 3.10+ and Git installed, run these commands in PowerShell.

```powershell
python -X utf8 -B r34_codec.py scratch/r34fixture read '=PAB62'
python -X utf8 -B r34_codec.py scratch/r34fixture write 'At c1681ca6 I ran the tests for clean_label, split_tag. Only test_clean_label_tab, test_clean_label_newline, test_split_tag_nested failed.'
```

The second command returns the first signal. The reader uses the local Git objects and [fixed grammar](book.json). No scenario or answer file is read. Use the exact controlled English from the first command. The writer is a parser, with no general natural language understanding.

Both endpoints generate the same local index. The shared revision pins the example. P through Z follow the first-parent history. The first tree assigns file names in path order, functions in path and definition order and test numbers in source order. Each function has three tests. The index also derives the function changed by each later commit. This small prototype assumes fixed paths, stable return lines and definitions, a linear history and one changed function per commit. Its fixed-size labels are scoped to that fixture. Reordering the root or changing that history requires a new agreement. A human reading a signal can always ask the local program for its full sentence.

A test result uses one failure digit per function, ordered as written. The first failing test contributes 1, the second 2, the third 4. Sum them. A single 0 means all listed groups passed. Thus the two digits in =PAB62 say tests two and three failed for A and test two failed for B. P means the initial revision. Both sides already have the test file. Only the status has to cross. Tests refer to the three source definitions rather than the alphabetical order printed by unittest.

## Reproduction

The repository is already available under `scratch/r34fixture`. On a fresh private installation only, run `python -B r34_fixture.py` from the project root to create the repository and execute all tests at every step. It refuses to overwrite an existing fixture. Only run the provided synthetic code. Artifacts in logs and diffs preserve the actual text retained for pricing. Paths in failed tests are shortened to “fixture” for privacy. Elapsed times vary by run.

Use the project virtual environment with the cached tokenizers and local scratch utilities on its import path for `r34_bench.py` and `audit34.py`. The benchmarks read the frozen [aggregate](mix.json). They need no private source messages. The audit checks the index at the earlier revision T, replays the final tests, checks every reported test outcome and validates the 60 round trips. It does not invoke a cloud agent.

The price comparison charges two endpoints for instructions, a send and read per message, one deduplicated name lookup at the receiving desk, and each explicitly requested review artifact. JSON, CLI wrappers and the stored human-facing copy are local. The receiver is assumed to retain prior identity lookups across the exchange. The ledger also gives uncached and complete-index variants. No time or model cost is inferred from running Git.
