# Round 35: real names, short reads

Free count on the 60 messages and the Rill repository of round 34. No model was called.

- `r35_codec.py`: both forms, the reader, the short log and the short change
- `r35_bench.py`: every arm, every idea alone, the ladder. Run `.venv/Scripts/python -X utf8 -B r35_bench.py`
- `audit35.py`: second count from the stored lines, damaged messages, byte checks. Same way to run
- `ALL.md`: all 60 messages. `cost.json`, `alone.json`, `ladder.json`, `reads.json`, `teach.json`, `side.json`: the numbers
- `sources/*.sha`: the Blood and Rattle commits that were read. Their text is not stored in Git

The program refuses names it cannot tell apart. It knows only this fixture's layout: tests named `test_<function>_<case>`, three per function, one changed function per fix. A passing log is rebuilt byte for byte. A failing log is shortened to every failed case with its own assertion, and its traces stay in the original file.
