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

**How few tokens can a handover take?**
In round 8, three either-or decisions took 4.35 tokens, written plus read, against 41.35 in normal writing. Two of 20 jobs went wrong. For decisions sent one at a time we have [a proof](../lab/PROOF.md) that each side needs at least one token. Several decisions sent together can take less.

**So can I use it for my agents' reports?**
Not yet. It works for choices from a fixed list. We haven't tested it on reports in prose.

**Who decides, the agent or the program?**
In the 4.35 result, the agents. The program only passes the choice on and keeps warnings in full. In the 1.58 result no agent decides anything, because the decisions are already in a record.

**Does the text to paste save tokens?**
Not yet. In 20 small jobs it cost 2% more than normal writing. With our file reader it cost 1.6% less. We don't know yet about long jobs. See [Talk](../talk/README.md).

**Is that text smaller than Caveman?**
The instruction is, 55 tokens against 1,787. The messages themselves are about the same length. [The details](../talk/README.md#talk-against-caveman)

**Which languages does it know?**
The warning keywords are mostly English. Repeating rows are found in any language.

**Why does it say "words include names"?**
The notes count every word, so a hidden name shows up only as part of a word count.
