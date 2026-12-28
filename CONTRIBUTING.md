# Contributing

You don't need to be an expert, and a failed trial is a real contribution.

> **Invented logs only.** Never add real logs, names, keys, account details or paths from your computer. Check pictures and replies too.

## Five minutes: test your own idea

You need a command that takes a log file as its last argument and prints a shorter text.

```sh
git clone https://github.com/BobbyWu-Git/wjnscript
cd wjnscript
pip install . tiktoken==0.14.0
python bench/run.py --out scratch/mine -- python my_shortener.py
```

This runs your command on the ten logs of round 6 and counts tokens. No model is asked. To see our number, use `wjnscript audit` in place of `python my_shortener.py`. The first run downloads a public word list for counting.

Then open a [new result](https://github.com/BobbyWu-Git/wjnscript/issues/new/choose) and tell us what happened. No code yet? Open a new idea instead.

## Score it with a model

Fewer tokens only count if the answers stay right. Bring your own model as a command that takes a prompt file and prints a JSON list of answers:

```sh
python bench/run.py --out scratch/scored --reader python my_reader.py -- python my_shortener.py
```

It asks the same 20 questions about each full log and each short one. Check your provider's price first: that is 20 requests. Give each request a fresh session without tools. Grading here is exact match, so a right answer in other words counts as wrong. Don't compare these scores with our graded ones.

## Add your result to the table

1. Copy [this record](results/r6-exchange-audit-sol.json) to a new file in `results/` and replace every value. Use your GitHub name for `who`, and `null` if you don't know the cost.
2. Put your prompts, replies and the command to repeat it in a new folder under `lab/`, and point `replies` to it.
3. Run these and commit what changed:

```sh
python bench/results.py --write
python docs/assets/draw.py
python -m unittest
```

The tests need [Node.js](https://nodejs.org) 22 or newer for one cross-check.

## Rules for a fair claim

- The goal per reader: at most 20% of the tokens and at most two fewer right answers of 200.
- Count everything: instructions, questions, replies, lookups and any model you used to shorten.
- The logs here are public, so results on them are practice. A real claim needs new logs, written after you freeze your program, with the answers fixed before the test.
- Keep the misses in.

## Good to know

- `src/wjnscript/` is the program. `lab/` holds the frozen rounds, please leave those files as they are.
- A test checks that the program is the one we measured. If you change how a view is made, it is a new version and needs a new round. Say so in your pull request.
- [First tasks](docs/first-tasks.md) lists small jobs.
