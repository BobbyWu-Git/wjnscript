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

### 6. Seven sheets, read by a second model
In round 10 a program read the seven letters. Give them to a second model instead, with its own list of places, and count how many of the seven it files right. Use new invented jobs.
Files: `lab/round10/PLAN.md`, `examples/batch.json`, `results/`

### 7. A report written by a script
Much of a report is known to the machine: which files changed, which tests ran. `wjnscript observe` covers one file and one test. Make it write that part for a whole job, so the agent adds only what the script can't know.
Files: `src/wjnscript/resolve.py`, `examples/`

### 8. Talk on real prose
Take an invented job where agents report to each other in prose over many turns. Run it with and without the text to paste, and count everything.
Files: `talk/`, `results/`

### 9. The handover on another model
Run jobs like those of round 10 with a model we haven't used, with normal writing next to it, and count everything. [The records](../lab/RECORDS.md) hold the 20 jobs. They are public, so results on them are practice.
Files: `lab/RECORDS.md`, `results/`

### 10. Notice a lost warning
In round 35 a message like `reject clean_label: reason. Do not change whitespace inside a label.` is still complete when the last sentence is lost. Let the sending program record, outside the text, that a warning belongs to the message, and let the reading program refuse the message without it.
Files: `lab/r35_codec.py`, `lab/audit35.py`

### 11. Coding messages in a real repository
The round 35 program refuses every layout but its own. Make it read the names, files and tests of an open source project, and count the 60 kinds of messages again.
Files: `lab/r34_codec.py`, `lab/r35_codec.py`

### 12. Test another log reader
Run the ten round 6 logs with a model we haven't used. [Contributing](../CONTRIBUTING.md#score-it-with-a-model) shows how.
Files: `results/`
