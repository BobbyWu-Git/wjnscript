# Getting started

You need Python 3.10 or newer. Nothing else.

## Install

```sh
pip install https://github.com/BobbyWu-Git/wjnscript/archive/main.zip
```

With [uv](https://docs.astral.sh/uv/):

```sh
uv tool install https://github.com/BobbyWu-Git/wjnscript/archive/main.zip
```

Check it:

```sh
wjnscript --version
wjnscript demo
```

If your shell can't find `wjnscript`, use `python -m wjnscript` instead.

## Shorten a log

Save the output first, then read the short view:

```sh
pytest -v > build.log
wjnscript audit build.log
```

Got a question in mind? Say so. Lines that match it are more likely to stay:

```sh
wjnscript audit build.log --task "Which test failed, and may we deploy?"
```

`audit` prints to the screen and never changes `build.log`. The log must be UTF-8 text. In Windows PowerShell 5, save it with `pytest -v | Out-File -Encoding utf8 build.log`.

## Read the view

```text
[L208-210]                      these lines come from 208 to 210 of the log
tests/test_refunds.py::test_207 FAILED
...
[gaps within L1-244, 238 omitted: number 238 002..240, state 238 PASSED, word 1190 cart..tests]
```

The last line is the note about what is hidden: 238 lines, with 238 numbers from 002 to 240, and the state PASSED 238 times. If a hidden value matters, open the log at those lines.

## Use it with an agent

Any agent that can run a command can use it. Add this to your `AGENTS.md` or `CLAUDE.md`:

```text
For logs longer than 100 lines, run `wjnscript audit FILE --task "your question"` first.
The view leaves lines out. Open the original for exact numbers, counts, permissions
and safety decisions, or when the note mentions a value you need.
```

We tried the command by hand with Codex and Claude Code. Claude Code asks before it runs a new command, so allow `wjnscript` once.

## Read part of a file

```sh
wjnscript read app.py --lines 40-60
```

This prints an outline and those lines. `--edit` prints the whole file, byte for byte.

## Try Talk

`wjnscript talk` prints a short text to paste into each agent. It is experimental and has not saved tokens on small jobs. [Numbers and how to test it](../talk/README.md)

## Keep an exact archive

```sh
wjnscript fold build.log
wjnscript find build.log.wjn "FAILED"
wjnscript unfold build.log.wjn -o restored.log
```

`fold` saves a lossless copy as `build.log.wjn`. `unfold` gives you the same bytes back. The archive holds everything in the log, so protect it the same way.

Next: [how it works](how-it-works.md)
