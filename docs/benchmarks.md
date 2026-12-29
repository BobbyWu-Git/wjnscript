# Benchmarks

## Round 10, whole jobs with handovers

Twenty new invented jobs on GPT-6.3 Astra at low effort. Choices out of a list, with changes to tables:

| | Normal | Caveman ultra | Round 9 rule | Round 10 |
|---|---:|---:|---:|---:|
| All tokens, everything counted | 3,996,622 | 4,317,952 | 1,697,391 | 760,204 |
| Cached tokens in that total | 3,158,249 | 3,331,313 | 1,013,456 | 338,134 |
| Estimated credits | 203.27 | 233.71 | 147.62 | 88.01 |
| Requests | 182 | 182 | 80 | 36 |
| Tokens per handover | 56.41 | 38.22 | 1.14 | 0.83 |
| Jobs right of 20 | 18 | 19 | 20 | 20 |
| Seconds per job, added up | 336 | 488 | 182 | 86 |

**The goal:** at most half the tokens and half the credits of normal, a tenth of Caveman ultra's messages, and no fewer jobs right. Round 10 met all four. The older rule missed on credits.

On 16 jobs a program did the filing. Two jobs cost more credits than normal. Each job ran once per column, and several ran at the same time, so the seconds are no speed test.

**Code review, ten new jobs:** 638,405 to 429,859 tokens and 61.86 to 34.53 credits, 10 of 10 right in both. That is 33% and 44% less. The goal was half, so it missed.

[Talk](../talk/README.md) explains it and has [round 9](../talk/README.md#round-9-two-sheets-together), with a weaker model. To check the numbers, [open the packed records](../lab/RECORDS.md) and count again. It needs no model.

## Round 8, tokens per handover

Twenty new invented jobs on GPT-6.2 Sol, 40 handovers of three either-or decisions:

| | Normal | Be brief | Caveman ultra | WJNscript | Programs on both sides |
|---|---:|---:|---:|---:|---:|
| Written | 805 | 611 | 651 | 87 | 0 |
| Read | 849 | 655 | 695 | 87 | 63 |
| Per handover | 41.35 | 31.65 | 33.65 | 4.35 | 1.58 |
| Jobs right of 20 | 19 | 19 | 19 | 18 | 20 |
| All tokens, everything counted | 1,424,449 | 1,424,099 | 1,531,164 | 1,363,908 | 114,367 |

Written and read leave out the instructions, in every column. The last row counts everything.

**The goal:** a tenth of Caveman ultra per handover, and as many jobs right as normal writing. WJNscript reached 13% and got one job fewer, so it missed both. Two of its jobs stopped early, which makes its last number look better than it is. In the last column no agent decides anything.

[Talk](../talk/README.md) explains it, with the mended version and [the proof](../lab/PROOF.md).

To check it, run `python replay_round8.py new` in `lab/`. It needs no model.

## Round 7, whole jobs with Talk

Twenty new invented jobs on GPT-6.2 Sol, every token the Codex app reported:

| | Normal | Be brief | Caveman full | Caveman ultra | Talk | Talk + Read |
|---|---:|---:|---:|---:|---:|---:|
| Jobs right of 20 | 20 | 20 | 18 | 16 | 19 | 20 |
| All tokens | 1,314,526 | 1,314,553 | 1,414,399 | 1,414,389 | 1,342,696 | 1,292,982 |
| Loaded at every start | 1,278,498 | 1,278,448 | 1,278,382 | 1,278,440 | 1,301,254 | 1,278,280 |

**The goal:** fewer tokens than every other way of writing, and at most a tenth of Caveman ultra's messages in each team job. Talk missed both. Talk + Read had the fewest tokens, and passed the second part in 11 of 12 team jobs, so it missed too.

The tenth mostly measures the length of the instruction, not of the messages. [Talk](../talk/README.md) explains it and has the runs after the test.

To check it, run `python replay_round7.py fresh` in `lab/`. It needs no model.

## Round 6, the current log reader

Ten new invented logs, 200 questions. Sol (GPT-6.2 Sol) and Astra (GPT-6.3 Astra) are the models behind OpenAI's Codex. Each answered from the full log and from the short view, in separate sessions.

| | Sol, full log | Sol, short view | Astra, full log | Astra, short view |
|---|---:|---:|---:|---:|
| Right answers of 200 | 195 | 194 | 198 | 193 |
| Tokens, questions and answers included | 418,884 | 60,607 | 417,956 | 58,794 |
| Tokens, with everything the Codex app adds | 647,240 | 334,969 | 626,908 | 267,752 |
| Estimated Codex credits | 23.21 | 6.03 | 113.02 | 40.96 |
| Median seconds per log | 17.60 | 16.07 | 14.05 | 14.23 |

**The goal:** at most 20% of the tokens and at most two lost answers per reader. Sol made it. Astra lost five, so round 6 as a whole missed. A second set to confirm the result is incomplete, and we don't count any part of it.

### It depends on the log

| Logs | Sol, tokens kept | Sol, right of 100 | Astra, tokens kept | Astra, right of 100 |
|---|---:|---:|---:|---:|
| Five with long background documents | 17.5% | 97 → 97 | 17.0% | 100 → 97 |
| Five that are mostly routine rows | 12.1% | 98 → 97 | 11.8% | 98 → 96 |

About 55% of the first group and 95% of the second were routine rows. Logs with less routine will shrink less.

[Full report](../lab/round6/RESULTS.md) · [The six lost answers](../lab/round6/DIAGNOSIS.md) · [Questions and keys](../lab/round6/questions) · [Raw replies](../lab/round6/answers)

## How we count

- **Tokens** use the public o200k_base counter and include instructions, questions, replies and every extra lookup. Three other counters are in the full report.
- **Answers** are free text. A separate model graded them against keys written beforehand, without seeing which version an answer came from. One grade per question, so a few may be wrong.
- **Logs** are invented and written by a model that did not know the program. The program was frozen before they existed.
- **Speed** did not change in a way we can rely on.

Two readers from one company, ten logs, one run each. That is a small test. It can't tell you what happens on your logs.

## Check it yourself

This needs no model and no account:

```sh
git clone https://github.com/BobbyWu-Git/wjnscript
cd wjnscript/lab
python replay_round6.py
```

It rebuilds all ten logs and views, checks every saved reply and prints the totals. Its last line should say `NARROW MISS`, our word for a small miss like this one.

## Earlier rounds

[The trial notebook](trials.md) has every idea. [All result records](../results/README.md) are in one table. Round 2, single messages, is on the [Talk page](../talk/README.md#round-2-single-messages).
