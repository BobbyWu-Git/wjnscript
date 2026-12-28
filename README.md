<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" width="620" alt="WJNscript">
</picture>

**Short messages between AI agents. Short views of long logs.**

[![Release 0.5.0](docs/assets/badge-release.svg)](CHANGELOG.md)
[![Python 3.10 or newer](docs/assets/badge-python.svg)](pyproject.toml)
[![No dependencies](docs/assets/badge-dependencies.svg)](pyproject.toml)
[![MIT license](docs/assets/badge-license.svg)](LICENSE)

[Talk](#talk-shorter-messages-between-agents) · [Read](#read-shorter-logs) · [Get started](docs/getting-started.md) · [Benchmarks](docs/benchmarks.md) · [FAQ](docs/faq.md) · [Join in](CONTRIBUTING.md)

</div>

<!-- talk:start -->
<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/talk-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/talk-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/talk-dark.svg">
  <img src="docs/assets/talk-light.svg" width="100%" alt="Round 2, messages between agents. Messages, tokens for 30 messages: Normal 6,614, Short English 5,438 with 442 of 450 right answers, Caveman ultra 5,180 with 439 of 450 right answers, WJNscript 4,778 with 439 of 450 right answers. A whole job, new tokens both agents read: Repeat it all 1,114,180, Plain changes 139,075, WJNscript 132,530.">
</picture>
</p>
<!-- talk:end -->

Agents repeat themselves to each other and read long logs to find one line. WJNscript is an open experiment to cut both. Every trial is public, and lost answers are counted next to saved tokens.

- **Talk** is how agents write to each other. The simple version is being tested.
- **Read** is a command that shortens logs. [Use it today](#read-shorter-logs).

## Talk: shorter messages between agents

<!-- paste:start -->
> **Being tested now:** a short text you paste into any agent, with no program to install. It appears here, with its numbers, when the test is done.
<!-- paste:end -->

What we know so far, from [round 2](lab/HANDOVERS.md):

- **Shorter words help a little.** Our messages took 28% fewer tokens than normal writing and 8% fewer than [Caveman ultra](https://github.com/JuliusBrussee/caveman). Three models got 439 of 450 answers right with ours, 439 with Caveman's and 442 with plain short English.
- **Not repeating helps a lot.** Sending only what changed cut the new input by 88%. Plain English does nearly as well there, so the saving comes from what you leave out.

That is what the simple version builds on. [More about Talk](talk/README.md)

## Read: shorter logs

`wjnscript audit` prints the lines of a log that look important, plus a note about what it left out. It runs on your machine, needs no model and never changes your file.

<!-- hero:start -->
<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/hero-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/hero-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
  <img src="docs/assets/hero-light.svg" width="100%" alt="The same log twice. Left: 248 lines, 2,763 tokens. Right: the 15 lines WJNscript prints, 183 tokens. The failed test and the warning are still there.">
</picture>
</p>
<!-- hero:end -->

The last line on the right is the note: 238 lines are hidden, numbered from 002 to 240, and all of them say PASSED.

### Install

```sh
pip install https://github.com/BobbyWu-Git/wjnscript/archive/main.zip
```

Then try the built-in example, and your own log:

```sh
wjnscript demo
wjnscript audit your.log
```

### What it saves, and what it loses

<!-- result:start -->
Ten invented logs, 200 questions. Sol and Astra are GPT-6.2 Sol and GPT-6.3 Astra, the models behind OpenAI's Codex. Each answered once from the full log and once from the short view.

The goal is at most 20% of the tokens and at most two lost answers per reader. **Sol made it, Astra did not.** A second set to confirm this is incomplete.
<!-- result:end -->

<!-- numbers:start -->
<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/numbers-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/numbers-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/numbers-dark.svg">
  <img src="docs/assets/numbers-light.svg" width="100%" alt="Round 6, full log to short view. Sol 418,884 to 60,607 tokens and 195 to 194 right answers of 200, 1 lost; Astra 417,956 to 58,794 tokens and 198 to 193 right answers of 200, 5 lost, 2 allowed.">
</picture>
</p>
<!-- numbers:end -->

<!-- bill:start -->
**Your total falls less than the log does.** The Codex app adds its own instructions to every request. With those counted, Sol used 48% fewer tokens and Astra 57% fewer.
<!-- bill:end -->

[Full results](docs/benchmarks.md) · [Every reply](lab/round6/answers) · [Questions and keys](lab/round6/questions)

### A miss you can repeat

This log has a 250 ms limit and one request that took 262 ms.

<p>
<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/terminal-phone.svg">
  <img src="docs/assets/terminal.svg" width="100%" alt="Recording of the command on the example. The 250 ms limit is shown. The slow request is not. The last line says 160 lines are hidden, with numbers from 001 to 262.">
</picture>
</p>

The slow request is hidden. The note says some number went up to 262, but not which request it was. Go back to the log when one number decides.

### How it works

<!-- how:start -->
<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/how-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/how-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/how-dark.svg">
  <img src="docs/assets/how-light.svg" width="100%" alt="How it works: Read the log Your file stays as it is on disk. Spot the routine Rows with the same shape, over and over. Keep the rest Odd rows, warnings, stated limits. Name the gaps How many lines went, which values they had. If the model needs a hidden line, it opens the original.">
</picture>
</p>
<!-- how:end -->

These are plain text rules, with no model and no network. [Read more](docs/how-it-works.md)

### When to use it

| Good fit | Read the original instead |
|---|---|
| Test runs, builds and long command output | Exact counts and totals |
| Finding the odd line in many similar ones | Permissions and safety decisions |
| Handing a long session to another agent | Logs where every line says something new |

### Works with

Any agent that can run a command. We tried these two on the example above, and both named the failed test and the right rollback build:

- **Codex:** ask it to run `wjnscript audit build.log` before it reads the log.
- **Claude Code:** the same, once you allow the `wjnscript` command.

To make it a habit, add a line to your `AGENTS.md` or `CLAUDE.md`. There is one to copy in [Getting started](docs/getting-started.md#use-it-with-an-agent).

## The rounds so far

<!-- rounds:start -->
<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/rounds-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/rounds-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/rounds-dark.svg">
  <img src="docs/assets/rounds-light.svg" width="100%" alt="Every work-log round. Goal: at most 20% of the tokens and at most 2 answers lost per reader. Round 3 Fold: Sol 21% and 24 lost, Astra 13% and 7 lost. Round 4 Notes: Sol 78% and 3 lost, Astra 76% and -1 lost. Round 5a Focus: Sol 12% and 8 lost, Astra 12% and 23 lost. Round 5b Ledger: Sol 10% and 11 lost, Astra 10% and 7 lost. Round 6 Audit: Sol 14% and 1 lost, Astra 14% and 5 lost.">
</picture>
</p>
<!-- rounds:end -->

<details>
<summary><b>What each round tried</b></summary>

<br>

| Round | Idea | What happened |
|---|---|---|
| [1](lab/STRUCTURED.md) | A fixed short form for similar jobs | 41% fewer tokens in batches of ten. A single message costs more. |
| [2](lab/HANDOVERS.md) | Shorter spelling, many languages and symbols | Plain English words won most of the time. Sending only what changed saved far more. |
| [3](lab/context3/RESULTS.md) | Fold: fold repeats, look up the rest | Readers didn't know what to look for. |
| [4](lab/round4/RESULTS.md) | Notes: keep all the prose | Answers held up, but it kept too much. |
| [5a](lab/round5/RESULTS.md) | Focus: search with the question first | Lost the links between records. |
| [5b](lab/round5/second/RESULTS.md) | Ledger: keep what breaks a pattern | Odd numbers in similar rows got lost. |
| [6](lab/round6/RESULTS.md) | Audit: keep limits and odd rows, name every gap | Best so far. One reader passed, one lost three answers too many. Second set incomplete. |
| 7 | Talk: a short text you paste into any agent | Being tested now. |

The picture shows the log rounds. Rounds 1, 2 and 7 are about messages. Each round used different logs. Compare inside a row, not between rows.

</details>

[The trial notebook](docs/trials.md) lists every idea, including the ones we dropped.

## Join in

These ideas are still open:

- Keep the rows on both sides of every stated limit. It would fix the miss shown here.
- Save room for the second half of a pair, when one record needs another.
- Count what was left out per column, so a reader knows when not to answer.

[Test your own idea in five minutes](CONTRIBUTING.md) · [Small first tasks](docs/first-tasks.md) · [All results](results/README.md)

Failed trials are welcome. Please use invented logs only.

## Who made it

Idea and direction: Bobby Wu. Codex wrote the program, ran the tests and wrote down the trials. Claude planned the rounds, checked the results and published them.

[MIT license](LICENSE) · [Third-party notices](NOTICE)
