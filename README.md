<div align="center">

<!-- banner:start -->
<p>
<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/banner-phone.svg">
  <img src="docs/assets/banner.svg" width="100%" alt="WJNscript. Short messages between AI agents. Short views of long logs.">
</picture>
</p>
<!-- banner:end -->

[![Release 0.9.1](docs/assets/badge-release.svg)](CHANGELOG.md)
[![Python 3.10 or newer](docs/assets/badge-python.svg)](pyproject.toml)
[![No dependencies](docs/assets/badge-dependencies.svg)](pyproject.toml)
[![MIT license](docs/assets/badge-license.svg)](LICENSE)

[Coding agents](#messages-between-coding-agents) · [Talk](#talk-one-agent-hands-work-to-another) · [Read](#read-shorter-logs) · [Get started](docs/getting-started.md) · [Benchmarks](docs/benchmarks.md) · [FAQ](docs/faq.md) · [Join in](CONTRIBUTING.md)

</div>

WJNscript is an open experiment: can AI agents write less to each other and read less, and still get the job right? Every trial is public, and lost answers are counted next to saved tokens.

## Messages between coding agents

Rounds 33 to 36 are aimed at coding agents: run these tests, this one failed, I fixed that function, please review. Round 35 had GPT-6.3 Astra write and read 60 such messages about one small invented repository:

| 60 messages, written and read | Tokens | Questions right |
|---|---:|---:|
| Normal English | 3,210 | 180 of 180 |
| Caveman megacave, classical Chinese | 2,881 | 180 of 180 |
| Caveman ultra | 2,387 | 180 of 180 |
| Caveman megacave with the same help | 2,161 | 180 of 180 |
| Caveman ultra with the same help | 1,508 | 180 of 180 |
| **WJNscript** | **1,468** | **180 of 180** |

**39% fewer tokens than Caveman ultra, and all answers right. But the saving comes from the program, not from our language.** The program knows the files, functions and tests, and it adds the commit by itself. Give ultra the same help and it needs 1,508. That is no real difference. Megacave, added in round 36, costs more than ultra both ways.

**A whole run got only about 2% shorter**, 43,538 tokens against 44,457 for ultra, because the Codex app adds about 18,400 tokens of its own to every run.

An agent writes `tested clean_label fail tab newline, split_tag fail nested`. The program turns it into: "At c1681ca6 I ran the tests for clean_label, split_tag. Only test_clean_label_tab, test_clean_label_newline, test_split_tag_nested failed."

### One sentence, without a shared repository

The program above refuses anything outside its repository. For that there is now the open line: `bug: new ref, re-render. useMemo`. In round 37 Astra wrote and read 20 facts from 20 invented projects, rules included:

| 20 facts | Tokens | Questions right |
|---|---:|---:|
| Caveman megacave | 3,286 | 80 of 80 |
| **Open line** | **2,136** | **80 of 80** |
| Caveman ultra | 2,070 | 40 of 40 |

The short example is worded by hand. Astra wrote that fact in 29 tokens.

**35% fewer tokens than megacave, but here the saving comes from short English, not from our program.** Ultra does the same. The program only checks the first word: bug, changed, fixed, blocked, reject, run, ask, review or note.

```sh
wjnscript open --rule        # the writing rule for your agent
wjnscript open messages.txt  # check its lines
```

[All numbers](docs/benchmarks.md#round-37-the-open-line)

### What the 60 messages don't show

- **Real work.** The repository is small and invented, and the program only knows that one. No agent fixed a bug in this test.
- **Hard questions.** Everyone got everything right, so we can't see which way of writing breaks first.
- **A fair second look at ultra with help.** One of its requests was blocked, so it has one writing run and the others have three.
- **A perfect reader.** Our program would have refused or misread 22 of the 60 messages. We fixed that afterwards. It still can't see when a warning was cut off cleanly.

[All numbers](docs/benchmarks.md#round-35-messages-between-coding-agents) · [All 60 messages](lab/round17/ALL.md) · [Tests that were blocked or stopped](docs/benchmarks.md#blocked-and-stopped-tests) · [Count it again](lab/RECORDS.md#count-round-35-again)

## Talk: one agent hands work to another

<!-- talk:start -->
<p>
<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/talk-phone.svg">
  <img src="docs/assets/talk.svg" width="100%" alt="Round 10, whole jobs on GPT-6.3 Astra, every token counted. Picking from a list, with changes to tables, 20 jobs. Normal: 199,831 tokens and 10.16 credits per job, 18 of 20 jobs right. Caveman ultra: 215,898 tokens and 11.69 credits per job, 19 of 20 jobs right. WJNscript: 38,010 tokens and 4.40 credits per job, 20 of 20 jobs right. That is 81% fewer tokens and 57% fewer credits than normal. Code review, 10 jobs. Normal: 63,841 tokens and 6.19 credits per job, 10 of 10 jobs right. WJNscript: 42,986 tokens and 3.45 credits per job, 10 of 10 jobs right. That is 33% fewer tokens and 44% fewer credits than normal. On 16 of the 20 jobs a program did the filing. Two of them cost more credits than normal.">
</picture>
</p>
<!-- talk:end -->

Round 10 ran 20 new invented jobs on GPT-6.3 Astra, at low effort:

| | Tokens per handover | All tokens per job | Estimated credits per job | Requests per job | Jobs right |
|---|---:|---:|---:|---:|---:|
| Normal | 56.4 | 199,831 | 10.16 | 9.1 | 18 of 20 |
| Caveman ultra | 38.2 | 215,898 | 11.69 | 9.1 | 19 of 20 |
| **WJNscript** | **0.83** | **38,010** | **4.40** | **1.8** | **20 of 20** |

**81% fewer tokens and 57% fewer credits than normal, for one kind of work: choices out of a list, with changes to tables.** One agent reads a report and picks between two records, twice per report. Then the picks have to be filed.

**On 16 of the 20 jobs a program on the computer did the filing.** It knew where each pick belongs, so no second agent was needed. On the other four, a second agent filed them, and we saved 62% of the tokens but only 23% of the credits. **Two of the 20 jobs cost more credits than normal.**

A handover counts what one agent writes plus what the other reads, without instructions. "All tokens" counts everything.

### Where it saves less

**Code review: 33% fewer tokens, 44% fewer credits.** These were ten new jobs with two possible fixes for each bug. All ten were right, with normal writing too. We wanted to save half, so we missed that goal.

### How few tokens can it take?

The proof is about one kind of message: every review sheet asks two either-or questions, only the sender knows the answers, both sides have the same list in the same order, a message is one token, and no mistake is allowed. Then up to seven sheets always fit in one token and eight don't, because eight have 65,536 possible answers and only 55,622 texts are a single token on all four counters we use. If every sheet may wait equally long and warnings go straight to a third agent, no plan needs fewer agent starts than this one: send when seven are ready, the oldest is due, a warning comes or the work ends. A complete search over 8.4 quadrillion cases, every pattern of up to 14 time steps, found no gap, and a second program agrees.

[The proof with all its conditions](lab/round9/finite/PROOF.md) · [In plain words](lab/round10/PLAIN.md) · [A second reading](lab/PROOF.md#second-reading)

### What the 20 jobs don't show

- **Free conversation and long prose.** These jobs are choices from a list. Rounds 11 to 32 tried free messages and [found no saving we can stand behind](docs/benchmarks.md#rounds-11-to-32-free-messages-and-made-up-signs).
- **Other models.** Round 9 used the weaker GPT-6.2 Sol, also at low effort. It got 15 of 20 jobs right, against 19 with normal writing.
- **Other prices.** The credits depend on what cached tokens cost.
- **A second model reading seven sheets at once.** In our test one model wrote them and a program read them. Only two of the 20 jobs had seven.

### Try it

You need Git and Python 3.10 or newer, no model and no account:

```sh
git clone https://github.com/BobbyWu-Git/wjnscript
cd wjnscript
pip install .
wjnscript batch examples/batch.json examples/batch-map.json --log review.json
wjnscript bundle review.json --section 1
```

In this example an agent answered seven sheets with `CAABBAC`. The first command files the picks, the second writes them out in full sentences.

[Everything about Talk](talk/README.md) · [All numbers](lab/round10/new/RESULTS.md) · [Every reply, packed](lab/RECORDS.md)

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
| [9](lab/round9/new/RESULTS.md) | Let two sheets wait and go together | 57% fewer tokens on Sol, but 15 of 20 right against 19. On Astra 20 of 20, the bill unknown. |
| [10](lab/round10/new/RESULTS.md) | Up to seven sheets at once, a program files where it can | 81% fewer tokens, 57% fewer credits, 20 of 20 right. Code review saved less than half. |
| [11 to 16](lab/round11/README.md) | Free messages: rules found by search, guesses, a shared plan | No saving we can count. Rounds 11 and 16 incomplete. |
| [17 to 26](lab/round11/r26/RESULTS.md) | Made-up signs, up to three facts in a few characters | 75% below ultra on sentences built for it. None of 40 ordinary messages fitted. |
| [27 to 30](lab/round12/r30/RESULTS.md) | Four signs in front of ordinary messages | 37% below ultra, 96 of 96 right, but 14 tokens more than just passing the text on. |
| [31](lab/round13/RESULTS.md) | Letters for the parts of a job, written from facts | 8.6% below ultra, 62 of 62 right. The shortest mix saved 15% and lost two. |
| [32](lab/round14/RESULTS.md) | Words from other languages, names for events | Stopped. A request was blocked, only ultra has a result. |
| [33](lab/round15/README.md) | A grammar with a reader program, size only | 6% below ultra with its rules. Goal of 25% missed. |
| [34](lab/round16/README.md) | Coding messages with numbered names from Git, size only | 24% below ultra. Goal of 25% missed by 24 tokens. |
| [35](lab/round17/README.md) | Real names, short reads, the program adds the commit | 39% below ultra, all right. Ultra with the same help is as good. |
| [36](lab/round18/README.md) | Caveman's classical Chinese on the same messages | Ours is 49% below it, 32% with the same help. It won the React example. |
| [37](lab/round19/README.md) | One sentence without a shared repository | 35% below classical Chinese, all right. Ultra is as good. |

The picture shows the log rounds. Rounds 1, 2 and 7 to 37 are about messages. Each round used different logs. Compare inside a row, not between rows.

</details>

[The trial notebook](docs/trials.md) has all 1,104 rows: what worked, what failed, what is open, and what can't work.

## Join in

These ideas are still open:

- Keep the rows on both sides of every stated limit. It would fix the miss shown here.
- A real repository: the same coding messages where names, files and tests don't follow one pattern.
- A whole bug fix with two agents, every token counted.
- Record outside the message that a warning belongs to it, so a lost one is noticed.
- The same handover on another model.
- Seven sheets at once, read by a second model instead of a program.
- Save room for the second half of a pair, when one record needs another.
- Count what was left out per column, so a reader knows when not to answer.

[Test your own idea in five minutes](CONTRIBUTING.md) · [Small first tasks](docs/first-tasks.md) · [All results](results/README.md)

Failed trials are welcome. Please use invented logs only.

## Who made it

Idea and direction: Bobby Wu. Codex wrote the program, ran the tests and wrote down the trials. Claude planned the rounds, checked the results and published them.

[MIT license](LICENSE) · [Third-party notices](NOTICE)
