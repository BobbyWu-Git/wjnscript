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

### 6. Send decisions together
One digit carries three either-or decisions. Three digits like `527` carry nine, and are still one token in o200k_base. Extend `relay` so that several decisions can wait and go together, and check that a refused one doesn't block the others.
Files: `src/wjnscript/relay.py`, `examples/`

### 7. A report written by a script
Much of a report is known to the machine: which files changed, which tests ran. `wjnscript observe` covers one file and one test. Make it write that part for a whole job, so the agent adds only what the script can't know.
Files: `src/wjnscript/resolve.py`, `examples/`

### 8. Talk on real prose
Take an invented job where agents report to each other in prose over many turns. Run it with and without the text to paste, and count everything.
Files: `talk/`, `results/`

### 9. Test another reader
Run the ten round 6 logs with a model we haven't used. [Contributing](../CONTRIBUTING.md#score-it-with-a-model) shows how.
Files: `results/`
