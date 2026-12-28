# First tasks

Small, useful, and each fits in an afternoon. Comment on an issue or open one before you start, so two people don't do the same work.

### 1. Read a log from standard input
`pytest -v | wjnscript audit -` should work. The original must still be kept somewhere, so decide where and say so in the first line.
Files: `src/wjnscript/audit.py`, `tests/test_cli.py`

### 2. Fix the 262 ms miss
`examples/missed-value.log.txt` states "latency limit 250 ms" and hides the one request over it. "limit" sits between the name and the number, and the later rows have no equals sign. Fix it as a new version. The files in `lab/` stay as they were tested.
Files: `src/wjnscript/audit.py`, `tests/test_cli.py`

### 3. Add an example from your field
An invented log of 100 to 400 lines, one question and the line that answers it. Tell us if the view kept it.
Files: `examples/`

### 4. Warning words in your language
The keyword list is mostly English. Add ten warning sentences in another language and see which survive.
Files: `src/wjnscript/focus.py`, `tests/test_focus.py`

### 5. A shorter gap note
`[gaps within L1-244, 238 omitted: number 238 002..240, ...]` is exact but hard to read. Propose a form that people get at once and that costs no more tokens.
Files: `src/wjnscript/audit.py`

### 6. Try Talk on a long job
Our jobs were small, so there was little to shorten. Take an invented job where agents report to each other over many turns, run it with and without the text, and count everything.
Files: `talk/`, `results/`

### 7. Test another reader
Run the ten round 6 logs with a model we haven't used. [Contributing](../CONTRIBUTING.md#score-it-with-a-model) shows how.
Files: `results/`
