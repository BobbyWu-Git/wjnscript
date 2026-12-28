# Talk

How agents write to each other, with fewer tokens. There are two parts:

- **[Handovers](#round-8-tokens-per-handover):** a program sits between the agents, and routine decisions travel as one digit.
- **[A text to paste](#the-text)** for ordinary messages. No program needed.

Both are experiments. Neither makes the whole bill smaller yet when agents do the deciding.

## Round 8: tokens per handover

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

### The lower limit

[The proof](../lab/PROOF.md) covers one kind of handover: three either-or choices, sent at once, warnings in full.

1. Three either-or choices have eight possible answers, and the receiver needs a different message for each.
2. A message can't be empty, so that is at least one token written and one read. Eight digits do it.
3. The warnings in our 20 jobs add 63 tokens to read. That makes 143 tokens for 40 handovers, 3.58 each. A tenth of Caveman ultra would be 134.6.

**It is not the least that two agents need.** It counts each decision by itself. If five decisions wait and go together, one token can carry all five, so the floor falls to about 0.2 per decision and side. We haven't tested that. The proof also says nothing about whether an agent decides right.

[In plain words](../lab/round8/PLAIN.md) · [Second reading](../lab/PROOF.md#second-reading) · [Full report](../lab/round8/new/RESULTS.md) · [How we counted](../lab/round8/METHOD.md) · [Every reply](../lab/round8/new/runs)

### Try the program

```sh
wjnscript relay examples/relay.json --log review.json
wjnscript explain review.json
wjnscript resolve examples/form.json --log work.json
```

`relay` checks a chain of handovers and prints what to deliver. `explain` writes the saved chain out in full sentences, for you. `resolve` settles one handover from local records alone. They only read and write files, and never approve anything.

### What it does not show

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

`result.json` holds the numbers in the picture on the front page, `jobs.json` those in the round 7 picture, `paste.txt` the text. After a change, run `python docs/assets/draw.py`.
