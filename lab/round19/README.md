# Round 37: the open line

One sentence about anything, without a shared repository: `bug: new ref, re-render. useMemo`. One of nine first words, a colon, the fact in a few plain words.

20 facts from 20 invented projects. Number 1 is the React example of Caveman's page. A fresh AI helper wrote the other 19 and their questions without knowing what they were for. GPT-6.3 Astra wrote them in three ways, other runs read them and answered two questions each: what, and why.

| | Written | Writing rule | Read | Together | Messages alone, one way | Right |
|---|---:|---:|---:|---:|---:|---:|
| Megacave, 2 passes | 1,609 | 68 | 1,609 | 3,286 | 1,571 | 80 of 80 |
| **Open line, 2 passes** | 1,035 | 66 | 1,035 | **2,136** | 976 | 80 of 80 |
| Ultra, 1 pass | 1,002 | 66 | 1,002 | 2,070 | 969 | 40 of 40 |

- **Passed:** 35% fewer tokens than megacave, no wrong answer, and the program accepted all 40 lines. The open line was shorter on every one of the 20 facts.
- **The gain is short English, not our form.** Ultra is 3% cheaper still, which we call no real difference. Without the first word our lines cost 940 instead of 976.
- **What the program does:** it checks the first word and that it is one line. It doesn't shorten anything and can't check a fact or a name.
- **As the model wrote it, the React fact took 29 tokens** as an open line, 28 in ultra and 56 in megacave. The record asked for more than Caveman's 13-token example says.
- All answers were right, so the questions don't show which form breaks first. Nobody tried to answer them without the messages.
- The rules for megacave and ultra are our own short wordings.
- The nine first words were set before the facts were seen. The number of passes was cut afterwards, for the price, before the first run.

[Plan, written first](PLAN.md) · [The facts](facts.json) · [Table](table.json) · replies in `runs/`
