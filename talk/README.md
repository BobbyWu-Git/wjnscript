# Talk

How agents write to each other, with fewer tokens. It is a short text you paste into each agent. No program, no list of signs to learn.

**It does not save anything yet.** This page shows what we measured, and why.

## The text

```text
For agents and work notes, send only new essentials. Give replacements as final values
alone. Batch exceptions. Keep exact facts and units. No hidden codes. Silence never
grants permission. Use plain full sentences for people, warnings, prohibitions,
permissions, irreversible steps and uncertainty.
```

**Experimental, tuned after the test.** It is 55 tokens. `wjnscript talk` prints it too.

To read a short message in full, ask the agent: "Say that in full sentences for a person, preserving every fact, limit and uncertainty. Add nothing."

## Round 7: whole jobs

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

## What it does not show

- One model, one run per job. All jobs were small and made from five patterns.
- Each agent started fresh for every turn. That makes long instructions look worse than in a long session.
- The agents were told which lines of a file to read. Finding them costs extra.

## Test it in your own work

We want to see longer jobs next, where agents really report to each other. You can help:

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

`result.json` holds the numbers in the picture on the front page, `paste.txt` the text. After a change, run `python docs/assets/draw.py`.
