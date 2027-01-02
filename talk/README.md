# Talk

How agents write to each other, with fewer tokens. There are two parts:

- **[Handovers](#round-10-the-whole-job):** a program sits between the agents, and routine choices travel as letters.
- **[A text to paste](#the-text)** for ordinary messages. No program needed.

Both are experiments. The first makes the whole bill smaller for one kind of work. The second does not save anything yet.

**Newest:** [messages between coding agents](../docs/benchmarks.md#round-35-messages-between-coding-agents), rounds 33 to 35. Shorter than Caveman ultra, but only because of the program around them.

## Round 10: the whole job

Twenty new invented jobs on GPT-6.3 Astra at low effort, in the Codex app. Each job has two to seven review sheets, 58 in all. A sheet brings a changed table and two either-or choices, and each choice has to be filed in the right place.

| Way of working | Tokens per handover | All tokens per job | Estimated credits per job | Requests per job | Jobs right |
|---|---:|---:|---:|---:|---:|
| Normal | 56.41 | 199,831 | 10.16 | 9.1 | 18 of 20 |
| Caveman ultra | 38.22 | 215,898 | 11.69 | 9.1 | 19 of 20 |
| Round 9, two sheets together | 1.14 | 84,870 | 7.38 | 4.0 | 20 of 20 |
| **Round 10** | 0.83 | 38,010 | 4.40 | 1.8 | 20 of 20 |

**All four goals were met on these jobs:** at most half the tokens and half the credits of normal, a tenth of the messages of Caveman ultra, and no fewer jobs right. Two more jobs right than normal is too few to call it more accurate.

### Where the saving comes from

1. **Known facts need no agent.** A program checks each table and writes down what changed.
2. **Choices wait and travel together.** One letter per sheet, up to seven sheets in one reply.
3. **A program files the picks when it knows where they belong.** Then no second agent has to start.

The third one decides whether the credits fall by half:

| | Jobs | All tokens per job, normal → ours | Credits per job, normal → ours | Right, normal → ours |
|---|---:|---:|---:|---:|
| The program knows the places | 16 | 214,659 → 34,272 | 10.53 → 3.82 | 14 → 16 |
| Only the second agent knows them | 4 | 140,519 → 52,962 | 8.71 → 6.72 | 4 → 4 |

In the second row the tokens fell by 62%, but the credits by only 23%. We chose which jobs were which before the test. **Two jobs, numbers 7 and 11, cost more credits than normal**, because normal writing reused more cached tokens.

### Code review

Ten new jobs, two bugs each, two possible fixes per bug:

| | All tokens per job | Estimated credits per job | Requests per job | Jobs right |
|---|---:|---:|---:|---:|
| Normal | 63,841 | 6.19 | 3.0 | 10 of 10 |
| Round 10 | 42,986 | 3.45 | 2.0 | 10 of 10 |

A third fewer tokens and 44% fewer credits. We wanted half and missed. A failed check has to wake an agent in both versions, so only one of three requests could go. Choosing between two ready fixes also says nothing about writing one.

### Seven sheets in one token

In practice runs, one agent answered seven sheets with a single word and was right 12 of 12 times. A program read the word. But the list of 16,384 words costs 25,832 tokens to load, so a reply of seven letters was cheaper over the whole job. That is what the 20 jobs used.

### What it does not show

- Free conversation or long prose. These are choices from a list.
- Another model. The next section has a weaker one, with an earlier version.
- Other prices for cached tokens.
- A second model reading seven sheets at once. Only two of the 20 jobs had seven, and there a program read them.

[In plain words](../lab/round10/PLAIN.md) · [Full report](../lab/round10/new/RESULTS.md) · [Code review](../lab/round10/review/RESULTS.md) · [What we fixed before the test](../lab/round10/PLAN.md) · [Every reply, packed](../lab/RECORDS.md)

## Round 9: two sheets together

The same kind of jobs, 20 new ones, at most two sheets per reply. GPT-6.2 Sol at low effort:

| Way of working | Tokens per handover | All tokens per job | Estimated credits per job | Jobs right |
|---|---:|---:|---:|---:|
| Normal | 65.35 | 150,710 | 0.83 | 19 of 20 |
| "Be brief" | 60.75 | 150,670 | 0.73 | 17 of 20 |
| Caveman ultra | 54.70 | 162,033 | 0.99 | 15 of 20 |
| WJNscript, two sheets together | 1.35 | 64,762 | 0.36 | 15 of 20 |
| WJNscript, one sheet at a time | 1.75 | 101,603 | 0.52 | 20 of 20 |

**57% fewer tokens, but four jobs fewer right, so it missed.** The right picks arrived every time. In five jobs the agent that files them wrote a wrong letter or an extra space.

On 20 other new jobs with GPT-6.3 Astra it got 20 of 20, the same as normal writing. The service reported no usage there, so we don't know what those jobs cost. That is why round 10 ran on a client that does report it.

[Full report on Sol](../lab/round9/new/RESULTS.md) · [On Astra](../lab/round9/astra/fresh/RESULTS.md) · [The five misses](../lab/round9/astra/diagnose/RESULTS.md) · [How we counted](../lab/round9/METHOD.md)

## How low can it go?

There are two proofs, each for one kind of message only.

**[Waiting allowed](../lab/round9/finite/PROOF.md).** The conditions: every sheet has two either-or questions. Only the sender knows the answers, and every combination is possible. Both sides have the same list in the same order. A message is one token, no mistakes, and nothing else may carry a hint, not even silence. Then:

1. Seven sheets have 16,384 possible answers, eight have 65,536. We found 55,622 texts that are one token on all four counters. So seven always fit, and eight don't.
2. If all sheets may wait equally long, stay in order, and warnings go to a separate agent at once, no plan needs fewer agent starts than this: send when seven are ready, the oldest is due, a warning comes or the work ends.
3. A search over all 8,403,829,949,774,376 cases of up to 14 time steps found no gap. A second program, written another way, gives the same totals.

**[Sent at once](../lab/PROOF.md).** Three either-or choices, no waiting, warnings in full: each side needs at least one token. In round 8 that made 143 tokens for 40 handovers, 3.58 each.

**Neither is the least that two agents need.** Change a condition and the number changes: a program that already knows the answer needs no message at all. The proofs also don't say whether an agent decides right.

[Second reading](../lab/PROOF.md#second-reading)

## Try the program

```sh
wjnscript batch examples/batch.json examples/batch-map.json --log review.json
wjnscript bundle review.json --section 1
```

`batch` takes the sheets, the letters an agent sent, and the list of places. It files the picks and saves a full record. `bundle` prints one part of that record in sentences. A missing answer keeps the job open, a warning puts it on hold, and an unknown letter is refused.

```sh
wjnscript capacity old.csv new.csv 752
wjnscript plan lab/round9/finite/events.json
```

`capacity` compares two tables and checks the total against a limit. `plan` shows when to send. The commands from round 8:

```sh
wjnscript relay examples/relay.json --log chain.json
wjnscript explain chain.json
wjnscript resolve examples/form.json --log work.json
```

`relay` checks a chain of handovers and prints what to deliver. `explain` writes the saved chain out in full sentences, for you. `resolve` settles one handover from local records alone.

They only read and write files. None of them asks a model, approves anything or publishes anything. They can't notice a warning nobody gave them.

## Round 8: tokens per handover

<p>
<picture>
  <source media="(max-width: 600px)" srcset="../docs/assets/handover-phone.svg">
  <img src="../docs/assets/handover.svg" width="100%" alt="Round 8, tokens per handover, with jobs right beside them. The table below has the numbers.">
</picture>
</p>

Twenty new invented jobs, two handovers each, on GPT-6.2 Sol in the Codex app. In each handover one agent reads a long report, picks one of two records three times, and tells the other agent. Instructions are not in the first number, for any row.

| Way of writing | Tokens per handover | Jobs right | All tokens, everything counted |
|---|---:|---:|---:|
| Normal | 41.35 | 19 of 20 | 1,424,449 |
| "Be brief" | 31.65 | 19 of 20 | 1,424,099 |
| Caveman ultra | 33.65 | 19 of 20 | 1,531,164 |
| **WJNscript** | 4.35 | 18 of 20 | 1,363,908 |
| **Programs on both sides** | 1.58 | 20 of 20 | 114,367 |
| WJNscript mended, same jobs again | 3.58 | 20 of 20 | 1,440,839 |

**The goal was a tenth of Caveman ultra, with no more mistakes than normal.** We missed both: 13%, and one more job wrong.

### What went wrong

In two jobs the agent wrote a sentence about a failed check where the program expects a digit. The program refused it and the job stopped. So 37 of 40 handovers arrived, and part of the lower total in our row comes from stopping early. [Both cases](../lab/round8/FAILURES.md)

We then told the agent that the program delivers the warnings by itself. With that, all 20 jobs were right. We had seen the mistakes before we fixed them, so this needs new jobs to count.

### What it costs

- **The code has to be taught.** It takes 207 tokens per agent, 309 in the mended version. If both agents remember it, the mended one pays for itself after 17 handovers against normal writing.
- **In this test nobody remembered.** Every turn started fresh and loaded it again, so the mended version used 1.2% more tokens than normal.

### Programs on both sides

If the decisions are already in a record on the machine, no agent has to pass them on. A program reads the record, a second one picks the work file. Five jobs had a warning, and only there an agent was woken to read it.

**No agent decided anything here.** The programs only read forms with fixed wording, and refuse everything else. "Signed" in these forms is just a word, it proves nothing about who wrote them.

[In plain words](../lab/round8/PLAIN.md) · [Full report](../lab/round8/new/RESULTS.md) · [How we counted](../lab/round8/METHOD.md) · [Every reply](../lab/round8/new/runs)

### What round 8 does not show

- The jobs are choices from a list. Real reports are prose, and we haven't tested that.
- One model, one run per job, all jobs made from one pattern.

## The text

**It does not save anything yet.** Round 7 below shows what we measured, and why.

```text
For agents and work notes, send only new essentials. Give replacements as final values
alone. Batch exceptions. Keep exact facts and units. No hidden codes. Silence never
grants permission. Use plain full sentences for people, warnings, prohibitions,
permissions, irreversible steps and uncertainty.
```

**Experimental, tuned after the test.** It is 55 tokens. `wjnscript talk` prints it too.

To read a short message in full, ask the agent: "Say that in full sentences for a person, preserving every fact, limit and uncertainty. Add nothing."

## Round 7: whole jobs

<p>
<picture>
  <source media="(max-width: 600px)" srcset="../docs/assets/jobs-phone.svg">
  <img src="../docs/assets/jobs.svg" width="100%" alt="Round 7, whole jobs. Almost all of each total is what the agent app loads at every start. The table below has the numbers.">
</picture>
</p>

Twenty new small jobs, all invented, on GPT-6.2 Sol in the Codex app: collecting stock counts, passing on a delivery, checking a setting, using a tool, answering a customer. We counted every token the app reported.

| Way of writing | Jobs right | All tokens | Against normal | Estimated credits |
|---|---:|---:|---:|---:|
| Normal | 20 of 20 | 1,314,526 | | 7.83 |
| "Be brief" | 20 of 20 | 1,314,553 | 0.0% | 7.82 |
| Caveman full | 18 of 20 | 1,414,399 | +7.6% | 13.45 |
| Caveman ultra | 16 of 20 | 1,414,389 | +7.6% | 13.06 |
| Talk | 19 of 20 | 1,342,696 | +2.1% | 8.89 |
| Talk + Read | 20 of 20 | 1,292,982 | −1.6% | 6.79 |

"Read" is [`wjnscript read`](../README.md#read-part-of-a-file). It gave the agents only the lines they needed, and it made the difference here, not Talk.

**Caveman's misses are about style.** Its facts were right in all 20 jobs. A blind judge marked down its short replies to customers, because we ask for full sentences there.

### Why shorter messages did not help

- **There was little to shorten.** Agents wrote about eight tokens per turn.
- **The start costs far more.** 97% to 99% of the tokens in the normal and Talk runs were what the app loads each time an agent starts.
- **Our first text backfired.** It said "Ask for the reply format." The agents began asking each other how to answer, and one delivery got lost that way.

### Talk against Caveman

Counting only what agents send each other, instructions included, Talk took 10.5% of what Caveman ultra took, and 9.1% together with Read. **That is not because the messages are ten times shorter.** It comes from Caveman's instruction, 1,787 tokens, being loaded at every start, against 55 for ours (67 in this test). Without the instruction texts, the two are about equal: the text above took 96% of Caveman's tokens, the one we tested first took 137%.

An agent that keeps running loads an instruction once and uses it many times. There this gap mostly goes away.

## After the test

We changed the text twice and ran the same 20 jobs again. The text at the top is the last one. It was tuned on these jobs, so this does not prove that it works on new ones.

| Way of writing | Jobs right | All tokens | Against normal | Messages against Caveman ultra | The same without instructions |
|---|---:|---:|---:|---:|---:|
| Talk, tested first | 19 of 20 | 1,342,696 | +2.1% | 10.5% | 137% |
| Talk + Read, tested first | 20 of 20 | 1,292,982 | −1.6% | 9.1% | 110% |
| Talk, text above | 20 of 20 | 1,317,408 | +0.2% | 7.8% | 96% |
| Talk + Read, text above | 20 of 20 | 1,291,978 | −1.7% | 7.8% | 97% |

The version in between lost one job, with and without Read. A reviewer wrote both the new limit, 50, and the change, 7 less. The builder took off 7 again and wrote 43. That is why the text says "Give replacements as final values alone."

[Full report](../lab/round7/fresh/RESULTS.md) · [The changes afterwards](../lab/round7/value/RESULTS.md) · [How we counted](../lab/round7/METHOD.md) · [Ideas we tried](../lab/round7/IDEAS.md) · [Every reply](../lab/round7/fresh/runs)

### What round 7 does not show

- One model, one run per job. All jobs were small and made from five patterns.
- Each agent started fresh for every turn. That makes long instructions look worse than in a long session.
- The agents were told which lines of a file to read. Finding them costs extra.

## Test it in your own work

We want to see jobs where agents really report to each other, in prose. You can help:

1. Pick a job that two or more of your agents do together, and run it as usual.
2. Paste the text into each agent and run the same job again in fresh sessions.
3. Compare the total tokens your app reports, and check that the work is still right.
4. [Tell us what happened](https://github.com/BobbyWu-Git/wjnscript/issues/new/choose), also when it got worse. Numbers only, please, no real messages or names.

One run each can differ by chance. A few runs of both say more.

## Round 2: single messages

An earlier test used 30 invented handovers. Three models answered 150 questions each about the messages.

| Writing style | Tokens, 30 messages | Sol | Astra | Haiku |
|---|---:|---:|---:|---:|
| Normal writing | 6,614 | not tested | not tested | not tested |
| Short English | 5,438 | 147 | 150 | 145 |
| Caveman ultra | 5,180 | 150 | 150 | 139 |
| WJNscript | 4,778 | 148 | 150 | 141 |

Sol and Astra are GPT-6.2 Sol and GPT-6.3 Astra. Haiku is Claude Haiku 5.5. Normal writing is the average of the same messages written by all three without being asked to be brief. 6 of the 30 WJNscript messages are word for word the Caveman ultra version.

Then ten jobs of 30 turns, counting only what both agents newly read: sending the whole state every turn took 1,114,180 tokens, only the changes in plain English 139,075, and only the changes in WJNscript wording 132,530. Not repeating yourself helps far more than shorter words.

[Report of round 2](../lab/HANDOVERS.md) · [Every style we tried](../lab/general/TABLE.md)

Caveman is [a separate project by Julius Brussee](https://github.com/JuliusBrussee/caveman). We compared against a fixed older version, linked in the reports.

## For maintainers

`result.json` holds the numbers in the picture on the front page, `handover.json` those in the round 8 picture, `jobs.json` those in the round 7 picture, `paste.txt` the text. After a change, run `python docs/assets/draw.py`.
