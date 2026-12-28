# How it works

This page is about `wjnscript audit`, the log reader. It uses fixed text rules. There is no model in it and it never goes online.

## What stays

- The first lines of each command's output
- Rows with an unusual shape among many similar ones
- Warnings, permissions, "do not", errors and failures
- Values near a stated limit, or measured before and after a change
- Rows about a name or number that also appears in a short record
- Lines that match your `--task`, while there is room

Two rows have the same shape when they differ only in numbers or single letters. `test_001 PASSED` and `test_002 PASSED` do.

The view aims for about 17% of the log. Lines it must keep can push it higher.

## What goes

Rows that repeat a common shape. Every group of hidden lines gets a note with how many went, and the kind, count and range of the values in them.

Before printing, the program changes each word, number, date and state once, in memory, and looks at whether the view would show it. Each value that would stay hidden must be counted in a note. If one is missing, the program stops with an error.

## What can go wrong

- **A range is not a row.** The note can say a number went up to 262. It can't say which request that was. [Try it](../examples/README.md#a-miss).
- **Limits are found by pattern.** Unusual wording or a unit written differently can slip through.
- **Warnings are found by keyword**, mostly English. Forty test sentences all survive. Yours may be new.
- **Prose shrinks less.** Text where every line says something new has little to leave out.

The exact rules are in [the method](../lab/round6/METHOD.md) and in [audit.py](../src/wjnscript/audit.py).

## The other views

| Command | What it does | Use it for |
|---|---|---|
| `audit` | Everything above | Reading a log |
| `focus` | Ranks lines for one question | Searching. It can miss links between records. |
| `ledger` | Skips repeating rows, without naming values | Comparing with round 5 |
| `fold` | Lossless archive with an outline | Keeping the original, looking things up |

`encode`, `decode` and `check` belong to an early experiment with short messages. See [the wire rules](../lab/SPEC.md).
