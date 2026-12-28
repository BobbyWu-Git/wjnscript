# Talk

How agents write to each other, with fewer tokens.

**The simple version is being tested now.** It is a short text you paste into any agent. No program, no list of signs to learn. When the test is done, the text appears here as `paste.txt` and its numbers replace the picture on the front page.

## What is measured so far

Round 2 used 30 invented handovers between agents. Three models answered 150 questions each about the messages.

| Writing style | Tokens, 30 messages | Sol | Astra | Haiku |
|---|---:|---:|---:|---:|
| Normal writing | 6,614 | not tested | not tested | not tested |
| Short English | 5,438 | 147 | 150 | 145 |
| Caveman ultra | 5,180 | 150 | 150 | 139 |
| WJNscript | 4,778 | 148 | 150 | 141 |

Sol and Astra are GPT-6.2 Sol and GPT-6.3 Astra, the models behind OpenAI's Codex. Haiku is Claude Haiku 5.5. Normal writing is the average of the same messages written by all three without being asked to be brief.

Then ten jobs of 30 turns, counting what both agents newly read:

| What gets sent | Tokens |
|---|---:|
| The whole state, every turn | 1,114,180 |
| Only the changes, in plain English | 139,075 |
| Only the changes, in WJNscript wording | 132,530 |

## What it does not show

- Haiku got four fewer answers right than with short English.
- 6 of the 30 WJNscript messages are word for word the Caveman ultra version. Part of that saving is Caveman's.
- Our goal was 20% under Caveman ultra. We reached 8%.
- These counts leave out what agents write and the history they read again on every turn. Round 7 counts whole jobs.

[Full report](../lab/HANDOVERS.md) · [Every style we tried](../lab/general/TABLE.md) · [Method](../lab/BENCHMARK.md)

Caveman is [a separate project by Julius Brussee](https://github.com/JuliusBrussee/caveman). We compared against a fixed older version, linked in the report.

## For maintainers

`result.json` holds the numbers in the picture. Update it, add `paste.txt`, then run `python docs/assets/draw.py`.
