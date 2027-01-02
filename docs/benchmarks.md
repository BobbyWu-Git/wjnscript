# Benchmarks

## Round 37, the open line

One sentence about anything, without a shared repository. 20 facts from 20 invented projects; number 1 is the React example of Caveman's page. A fresh AI helper wrote the other 19 and their questions without knowing what they were for. Each reader answered two questions per fact: what, and why.

| | Megacave | Open line | Ultra |
|---|---:|---:|---:|
| Written | 1,609 | 1,035 | 1,002 |
| Rule for writing | 68 | 66 | 66 |
| Read, no legend | 1,609 | 1,035 | 1,002 |
| **Together, o200k** | **3,286** | **2,136** | **2,070** |
| Together, cl100k | 4,459 | 2,136 | 2,064 |
| Together, Qwen | 3,117 | 2,174 | 2,098 |
| Together, DeepSeek | 2,950 | 2,180 | 2,118 |
| A whole run each way, with everything Codex adds | 46,067 | 44,909 | 44,842 |
| Questions right | 80 of 80 | 80 of 80 | 40 of 40 |
| Writing and reading runs | 2 and 2 | 2 and 2 | 1 and 1 |

- **Against megacave: 35% fewer**, and shorter on every one of the 20 facts. In a whole run that is about 3%.
- **Against ultra: 3% more, no real difference.** The saving comes from short English, not from our form. Without the first word our lines would be 36 tokens shorter each way, about the same as ultra.
- **The program accepted all 40 lines.** It checks the first word and that it is one line, nothing else.
- **The React example.** On Caveman's page megacave has the shortest answer, 13 tokens. The same facts are 10 as an open line and 10 in plain short English, worded by us by hand. When the model wrote the fact from our fuller record, it took 56 tokens in megacave, 29 as an open line and 28 in ultra.
- **The questions were easy.** Everyone got everything right, and we did not test how many can be guessed without the messages.
- The rules for megacave and ultra are short wordings of ours, not the whole skill text.

[Plan, written first](../lab/round19/PLAN.md) · [The facts](../lab/round19/facts.json) · [Table](../lab/round19/table.json) · [Count it again](../lab/RECORDS.md#count-rounds-36-and-37-again)

## Round 36, megacave on the 60 coding messages

The same messages, questions and model as round 35, below. Three writing and three reading runs for each row that is new here.

| | Written | Rules for writing | Read, with rules | Together | Right |
|---|---:|---:|---:|---:|---:|
| Megacave | 1,407 | 72 | 1,403 | 2,881 | 180 of 180 |
| Megacave with the same help | 1,009 | 115 | 1,038 | 2,161 | 180 of 180 |
| WJNscript, round 35 | 674 | 68 | 726 | 1,468 | 180 of 180 |

- **Ours is 49% below megacave, and 32% below it with the same help.** In a whole run that is 3% and 2%.
- **Megacave costs more than ultra** on these messages, with and without help.
- **Our program refused the React example**, so megacave won that one. The open line came after it.
- Each megacave reader got what its writer wrote. In round 35 the readers got one prepared text per form.

[Plan, written first](../lab/round18/PLAN.md) · [More](../lab/round18/README.md) · [Table](../lab/round18/table.json)

## Round 35, messages between coding agents

Sixty invented messages about one small invented Python repository, GPT-6.3 Astra at medium effort. In a reading run the model got all 60 messages and answered 60 questions with four choices each. In a writing run it got 60 facts and wrote 60 messages.

| Average per way of writing | Normal | Caveman ultra | Ultra with the same help | WJNscript |
|---|---:|---:|---:|---:|
| Written | 1,634 | 1,160 | 693 | 674 |
| Rules for writing | 16 | 70 | 113 | 68 |
| Read, with rules | 1,560 | 1,157 | 702 | 726 |
| **Together** | **3,210** | **2,387** | **1,508** | **1,468** |
| A whole run each way, with everything Codex adds | 45,280 | 44,457 | 43,578 | 43,538 |
| Questions right | 180 of 180 | 180 of 180 | 180 of 180 | 180 of 180 |
| Reading and writing runs | 3 and 3 | 3 and 3 | 3 and 1 | 3 and 3 |

"Together" leaves out what is the same for all: about 18,400 tokens the Codex app adds to each run, the questions, the facts and the answer letters.

- **Against ultra: 39% fewer.** In a whole run that is about 2%.
- **Against ultra with the same help: no difference shown.** We are 40 tokens lower, with one writing run to compare, and its writing rules were longer than they had to be.
- **The help is the program's work:** it knows every file, function and test, adds the commit, and shows the result of a test log and the changed function in place of the whole log and patch.
- **The model did not think** in any run, so we can't say if short messages make it think more.
- **Our program was too strict.** It would have refused or misread 22 of the 60 messages, because of a period at the end or a repeated "ok". The facts were right. It accepts all of them now.
- **One weak spot is open:** if a warning at the end of a message is cut off cleanly, the program does not notice.

Before the test we only counted the text, with the files the reviewer opens included: 1,149 tokens for ours, 2,668 for ultra, and 1,107 for ultra with the same help. There, ultra was slightly shorter.

[All 60 messages in every form](../lab/round17/ALL.md) · [The table](../lab/round17/test/table.json) · [Every run](../lab/round17/test/score.json) · [Count it again](../lab/RECORDS.md#count-round-35-again)

## Rounds 33 and 34, size only

No model read these. A program counted the text and checked that it can be turned back into the same sentences.

| | WJNscript | Caveman ultra | Saved | Goal |
|---|---:|---:|---:|---|
| Round 33, 124 messages written from facts, with rules | 3,458 | 3,694 | 6% | 25%, missed |
| Round 33, 284 earlier drafts, without rules | 12,410 | 11,392 | costs 9% more | |
| Round 34, 60 coding messages, with rules and files opened | 2,025 | 2,668 | 24% | 25%, missed by 24 tokens |

In round 34, ultra with the same numbered names needed 2,057. The names did the work there too.

[Round 33](../lab/round15/README.md) · [Round 34](../lab/round16/README.md)

## Rounds 11 to 32, free messages and made-up signs

All on GPT-6.3 Astra at low effort, with invented conversations. Tokens are written plus read, without the rules.

| Round | Test | WJNscript | Caveman ultra | Normal | Right: ours, ultra, normal |
|---|---|---:|---:|---:|---|
| 26 | 40 sentences built to fit the signs | 362 | 1,473 | 1,807 | 40, 36, 40 of 40 |
| 21 | 40 ordinary messages, signs or the full text | 3,865 | 3,105 | 3,781 | not read, 30, 39 of 40 |
| 30 | 96 new ordinary messages, four signs | 2,346 | 3,717 | 4,379 | 96, 92, 95 of 96 |
| 31 | 62 messages written from facts, with names | 1,662 | 1,818 | 2,230 | 62, 61, 57 of 62 |
| 31 | The same, shortest mix | 1,542 | 1,818 | 2,230 | 60, 61, 57 of 62 |

- **Round 26 is an exercise.** The sentences were made for the signs. Its rules cost 684 tokens per agent, and a whole run was 45,539 tokens against 45,580 for normal.
- **Round 21 is the other side of it:** none of the 40 ordinary messages fitted the signs, so it cost more than normal.
- **Round 30 passes a finished text on.** Just sending that text costs 2,332 tokens, 14 fewer than ours.
- **Round 31:** a whole run was 47,159 tokens with names, 47,259 normal, 48,573 with ultra.

[Rounds 11 to 26](../lab/round11/README.md) · [Round 30](../lab/round12/r30/RESULTS.md) · [Round 31](../lab/round13/RESULTS.md)

## Blocked and stopped tests

These have no full result, and we don't count them as one:

| Round | What happened |
|---|---|
| 6, second set | Stopped on request. Not published, no score. |
| 11 | Three of twelve pages stayed out after unanswered or refused requests. 66 of 96 messages can be compared, so there is no result for the whole set. |
| 16 | One writer sent nothing back, a later request failed. Practice only. |
| 15 | The version where the sender corrects a guess cost more than ultra, so nobody read it. |
| 18 | Two variants have no result: one request was declined, one ended with an error. |
| 21 | In a side test, only two pages came back from both sides. |
| 22 | One of five writers sent no text. The test ran on the other four. |
| 23 | The request to write with the new word list was declined. Size only. |
| 27 to 29 | Some pages never came back: 74 in round 27, 17 in round 28 and 13 in round 29. Only complete pages are compared. |
| 32 | All four of our writers ended without a usable reply. Only ultra has a result. One of them was tried once more and ended with "Request blocked", with no reason given. |
| 33 and 34 | Missed the size goal, so no model test was run. |
| 35 | One writing request for ultra with help was blocked. The Codex app sent it again by itself and got an answer, which we count. The two other runs of that kind were not sent. |

We don't know why the requests were blocked.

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
