# FAQ

**Is my log sent anywhere?**
No. The program runs on your machine and never goes online. If you give the view to a model, that model's provider sees the view.

**Does it change my file?**
No. It only reads it. `fold` writes a new file next to it and never overwrites one.

**Can I trust the short view?**
For finding your way, yes. For exact counts, permissions and safety decisions, open the original. In round 6 one reader lost one answer of 200 and the other lost five.

**How much will I save?**
Try it: `wjnscript audit your.log`. Routine output shrinks a lot. In our test the ten logs shrank to about 14% of the tokens. Counting everything the Codex app adds, 43% to 52% remained.

**Does it work with my agent?**
If your agent can run a command, it can use it. We tried Codex and Claude Code.

**Why not let a model write a summary?**
A summary costs tokens to write, and you can't tell what it dropped. This view copies lines unchanged and counts what it left out.

**Why not just use `grep`, `tail` or `pytest -q`?**
Use them when you know what to look for. This is for logs where you don't, and it tells the reader what is hidden. We haven't measured it against them.

**How is this different from Caveman or rtk?**
[Caveman](https://github.com/JuliusBrussee/caveman) makes agents answer in fewer words and also shrinks what they read. [rtk](https://github.com/rtk-ai/rtk) shortens the output of common commands. Both are finished tools with many users. WJNscript is an experiment that publishes its misses. We compared Talk with an older version of Caveman. We have not compared the log reader with either.

**Does it help coding agents?**
A little, so far. In round 35, 60 coding messages took 39% fewer tokens than with Caveman ultra, and every question about them was answered right. But ultra with the same help from a program was just as short, and a whole run got only about 2% shorter. It was one small invented repository. [The numbers](benchmarks.md#round-35-messages-between-coding-agents)

**Can I use the round 35 program on my repository?**
Not that one. `wjnscript open` works for any single sentence, but there [the saving is short English](benchmarks.md#round-37-the-open-line), not ours. The round 35 program only knows the invented one: a fixed pattern of test names, three tests per function, one changed function per fix. It is in `lab/` so that you can check our numbers.

**How few tokens can a handover take?**
In round 10 it was 0.83 on average, written plus read, against 56.4 in normal writing. It can be less than one because many handovers needed no message at all: a program already knew the facts. When only the sender knows the answers, [there is a limit](../talk/README.md#how-low-can-it-go), and it depends on how long the answers may wait.

**Will I save 81%?**
Only if your work looks like our test: choices from a fixed list, tables that change, and a program that knows where each choice belongs. In code review it was 33%. In free messages we found no saving we can stand behind.

**Why are credits down less than tokens?**
Cached tokens are cheap, and normal writing reuses more of them. In two of 20 jobs our way cost more credits.

**Does it work with real reports?**
Not tested. The whole jobs so far are choices from a list, and the coding messages are invented. We'd like to see [reports in prose](first-tasks.md#8-talk-on-real-prose).

**Does it work with any model?**
We don't know. With the weaker GPT-6.2 Sol, round 9 got 15 of 20 jobs right, against 19 with normal writing. The picks were right, but the agent that filed them made slips. Try a few jobs and check the result.

**Who decides, the agent or the program?**
The agent. The program checks tables, passes the choices on and files them. A missing or unknown answer never counts as a yes, and warnings go out in full sentences.

**Does the text to paste save tokens?**
Not yet. In 20 small jobs it cost 2% more than normal writing. With our file reader it cost 1.6% less. We don't know yet about long jobs. See [Talk](../talk/README.md).

**Is that text smaller than Caveman?**
The instruction is, 55 tokens against 1,787. The messages themselves are about the same length. [The details](../talk/README.md#talk-against-caveman)

**Which languages does it know?**
The warning keywords are mostly English. Repeating rows are found in any language.

**Why does it say "words include names"?**
The notes count every word, so a hidden name shows up only as part of a word count.
