<div align="center">

<!-- banner:start -->
<p>
<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/banner-phone.svg">
  <img src="docs/assets/banner.svg" width="100%" alt="WJNscript. Short messages between AI agents. Short views of long logs.">
</picture>
</p>
<!-- banner:end -->

[![Release 0.7.0](docs/assets/badge-release.svg)](CHANGELOG.md)
[![Python 3.10 or newer](docs/assets/badge-python.svg)](pyproject.toml)
[![No dependencies](docs/assets/badge-dependencies.svg)](pyproject.toml)
[![MIT license](docs/assets/badge-license.svg)](LICENSE)

[Talk](#talk-shorter-messages-between-agents) · [Read](#read-shorter-logs) · [Get started](docs/getting-started.md) · [Benchmarks](docs/benchmarks.md) · [FAQ](docs/faq.md) · [Join in](CONTRIBUTING.md)

</div>

<!-- talk:start -->
<p>
<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/talk-phone.svg">
  <img src="docs/assets/talk.svg" width="100%" alt="Round 8, tokens per handover, written plus read, instructions not counted. 20 new jobs, 40 handovers. Normal: 41.35, 19 of 20 jobs right. Be brief: 31.65, 19 of 20 jobs right. Caveman ultra: 33.65, 19 of 20 jobs right. WJNscript: 4.35, 18 of 20 jobs right. The goal was 3.37, a tenth of Caveman ultra. When the facts are already on the machine and programs hand over: 1.58, 20 of 20 jobs right.">
</picture>
</p>
<!-- talk:end -->

WJNscript is an open experiment: can AI agents write less to each other and read less, and still get the job right? Every trial is public, and lost answers are counted next to saved tokens.

## Talk: shorter messages between agents

How few tokens do two agents need for a handover? In round 8, one agent passes three either-or decisions to another, twice per job. A normal agent wrote "Attribution — 2, Spelling — 1, Chronology — 2". Ours wrote `5`, and a program between them writes it out in full.

**4.35 tokens per handover, but two jobs went wrong.** That is written plus read, on 20 new jobs, without the instructions on either side. Caveman ultra took 33.7 and normal writing 41.4, each with one job wrong. Our goal was a tenth of Caveman ultra. We reached 13%, so we missed it. A mended version got 3.58 and all 20 right, but on the same jobs, so that is not a new win.

**When the facts are already on the machine, it took 1.58.** Programs on both sides did the handover, and an agent was woken only for the five warnings. All 20 jobs were right, and the whole job took 92% fewer tokens than normal. No agent decided anything here, the program did. That is why it is so cheap.

**Between agents, the whole bill did not get smaller.** The mended version used 1.2% more tokens per job than normal, because our instruction and the agent app are loaded at every start.

### How low can it go?

We have [a proof](lab/PROOF.md) for one kind of handover: three either-or choices, sent at once, warnings in full. There are eight possible answers and a message can't be empty, so each side needs at least one token. With the warnings of our test that makes 3.58 per handover, more than the tenth we aimed for.

**It counts each decision by itself, and waiting beats it.** One token can carry about 17 bits, and a decision here needs 3. If five decisions wait and go together, one token can carry all five, so the floor falls from 1 token to about 0.2 per decision and side. That is the next trial.

**Not tested yet:** real reports. These jobs are choices from a list, and real reports are prose.

[Everything about Talk](talk/README.md) · [The proof in plain words](lab/round8/PLAIN.md) · [Every reply](lab/round8/new/runs)

### A text to paste, for ordinary messages

Experimental, and tuned after the test. Paste it into each agent. It is 55 tokens, and there is nothing to install.

<!-- paste:start -->
```text
For agents and work notes, send only new essentials. Give replacements as final values
alone. Batch exceptions. Keep exact facts and units. No hidden codes. Silence never
grants permission. Use plain full sentences for people, warnings, prohibitions,
permissions, irreversible steps and uncertainty.
```
<!-- paste:end -->

It does not save anything yet. In round 7, on 20 small jobs, it cost 0.2% more tokens than normal, all 20 right. The version we tested first cost 2% more, with 19 right. [Why](talk/README.md#round-7-whole-jobs)

[Test it in your own work](talk/README.md#test-it-in-your-own-work) and tell us, also when it makes things worse.

## Read: shorter logs

`wjnscript audit` prints the lines of a log that look important, plus a note about what it left out. It runs on your machine, needs no model and never changes your file.

<!-- hero:start -->
<p>
<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/hero-phone.svg">
  <img src="docs/assets/hero.svg" width="100%" alt="The same log twice. Left: 248 lines, 2,763 tokens. Right: the 15 lines WJNscript prints, 183 tokens. The failed test and the warning are still there.">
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
  <source media="(max-width: 600px)" srcset="docs/assets/numbers-phone.svg">
  <img src="docs/assets/numbers.svg" width="100%" alt="Round 6, full log to short view. Sol 418,884 to 60,607 tokens and 195 to 194 right answers of 200, 1 lost; Astra 417,956 to 58,794 tokens and 198 to 193 right answers of 200, 5 lost, 2 allowed.">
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
  <source media="(max-width: 600px)" srcset="docs/assets/how-phone.svg">
  <img src="docs/assets/how.svg" width="100%" alt="How it works: Read the log Your file stays as it is on disk. Spot the routine Rows with the same shape, over and over. Keep the rest Odd rows, warnings, stated limits. Name the gaps How many lines went, which values they had. If the model needs a hidden line, it opens the original.">
</picture>
</p>
<!-- how:end -->

These are plain text rules, with no model and no network. [Read more](docs/how-it-works.md)

### Read part of a file

`wjnscript read` prints an outline of a file and only the lines you ask for. This is the reader from the Talk test.

```sh
wjnscript read app.py --lines 40-60
wjnscript read app.py --edit
```

In the test, every agent was told which lines to read, so finding the right place is not measured. Use `--edit` before you change a file: it prints all of it.

### When to shorten a log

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
  <source media="(max-width: 600px)" srcset="docs/assets/rounds-phone.svg">
  <img src="docs/assets/rounds.svg" width="100%" alt="Every work-log round. Goal: at most 20% of the tokens and at most 2 answers lost per reader. Round 3 Fold: Sol 21% and 24 lost, Astra 13% and 7 lost. Round 4 Notes: Sol 78% and 3 lost, Astra 76% and 1 gained. Round 5a Focus: Sol 12% and 8 lost, Astra 12% and 23 lost. Round 5b Ledger: Sol 10% and 11 lost, Astra 10% and 7 lost. Round 6 Audit: Sol 14% and 1 lost, Astra 14% and 5 lost.">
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
| [7](lab/round7/fresh/RESULTS.md) | Talk: a short text you paste into any agent | No saving yet. 2% more tokens than normal, 1.6% less with the file reader. |
| [8](lab/round8/new/RESULTS.md) | Handover: one digit for three decisions, a program in the middle | 4.35 tokens per handover, 13% of Caveman ultra. Goal missed, two jobs wrong. |

The picture shows the log rounds. Rounds 1, 2, 7 and 8 are about messages. Each round used different logs. Compare inside a row, not between rows.

</details>

[The trial notebook](docs/trials.md) lists every idea, including the ones we dropped.

## Join in

These ideas are still open:

- Keep the rows on both sides of every stated limit. It would fix the miss shown here.
- Let several decisions wait, then send them in one token.
- Let a script write the routine report, so the agent adds only what the script can't know.
- Save room for the second half of a pair, when one record needs another.
- Count what was left out per column, so a reader knows when not to answer.

[Test your own idea in five minutes](CONTRIBUTING.md) · [Small first tasks](docs/first-tasks.md) · [All results](results/README.md)

Failed trials are welcome. Please use invented logs only.

## Who made it

Idea and direction: Bobby Wu. Codex wrote the program, ran the tests and wrote down the trials. Claude planned the rounds, checked the results and published them.

[MIT license](LICENSE) · [Third-party notices](NOTICE)
