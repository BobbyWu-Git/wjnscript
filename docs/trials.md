# Trial notebook

Every idea we tried in ten rounds, 393 rows, sorted by how it ended. Inside each part the rows are grouped by subject.

| | [Works](#works) | [Failed](#failed) | [Not decided](#not-decided) | [Proven impossible](#proven-impossible) | [Not tried](#not-tried) |
|---|---:|---:|---:|---:|---:|
| Words and symbols | 14 | 0 | 77 | 1 | 0 |
| What both sides remember | 33 | 0 | 0 | 0 | 1 |
| Shorter views of long logs | 5 | 5 | 62 | 1 | 7 |
| Handing work over | 46 | 3 | 91 | 0 | 0 |
| When to send, and the limits | 7 | 0 | 34 | 6 | 0 |
| **All** | **105** | **8** | **264** | **8** | **8** |

Looking for a word? Press Ctrl+F. Looking for the reason behind a decision in rounds 1 to 8? See [the notebook by round](trials-by-round.md).

## How to read a row

- One row is one idea in one setting. The same idea can work in one test and stay open in another.
- R1 to R10 are the rounds. Sol, Astra and Haiku are models. Three numbers with slashes follow that order.
- "194 → 171" means right answers before and after. "8 down" counts the jobs that got worse, and p is the chance of seeing that by luck.
- "+3,106 units*" is a planning number: about how many more jobs would show a difference of five points. It is not a promise.
- The four counters are o200k, cl100k, Qwen and DeepSeek.
- We made many comparisons, so one that failed here may do better elsewhere.
- Numbers 365 to 372 are missing on purpose. They were checks of our own pages, not ideas.

## Works

105 rows. In use, or did its job in the named test. A part can work while the whole test missed its goal. Controls such as normal writing are here too.

**Words and symbols**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 1 | Use terse English | First 40 records | 1030–1042 vs 1030–1042 over two counters, 400/400 both | [STRUCTURED.md](../lab/STRUCTURED.md) |
| 4 | Share the header of ten structured records | First 40 records | 606–613 vs 1030–1042 over two counters, 400/400 both | [STRUCTURED.md](../lab/STRUCTURED.md) |
| 9 | Use telegraphic English (english) | R2 · 30 handovers | 5,438 vs 5,180 ultra, four counters 5,438–5,771, correct 147/150/145 of 150 | [general/TABLE.md](../lab/general/TABLE.md) |
| 10 | Use Caveman ultra (ultra) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, correct 150/150/139 of 150 | [general/TABLE.md](../lab/general/TABLE.md) |
| 14 | Restore the risky reductions after five passes (final) | R2 · 30 handovers | 4,778 vs 5,180 ultra, four counters 4,778–5,204, correct 148/150/141 of 150 | [general/TABLE.md](../lab/general/TABLE.md) |
| 82 | Choose a single recognized spelling for names | R2 · 16 meanings | 13/16 met all four counters and three readers. Alternatives include Short 3, Math 1, Spanish 1, Code 1 | [general/map.md](../lab/general/map.md) |
| 83 | Choose a single recognized spelling for numbers | R2 · 15 meanings | 12/15 met all four counters and three readers. Alternatives include none | [general/map.md](../lab/general/map.md) |
| 84 | Choose a single recognized spelling for other nouns | R2 · 192 meanings | 122/192 met all four counters and three readers. Alternatives include Short 17, Code 13, Punctuation 4, Math 2 | [general/map.md](../lab/general/map.md) |
| 85 | Choose a single recognized spelling for phrases | R2 · 66 meanings | 19/66 met all four counters and three readers. Alternatives include Code 5, Chinese 3, Spanish 2, Punctuation 2, Short 2, Latin 2, German 1, Kanji 1, Math 1 | [general/map.md](../lab/general/map.md) |
| 86 | Choose a single recognized spelling for relations | R2 · 42 meanings | 39/42 met all four counters and three readers. Alternatives include Punctuation 2, Latin 1, Spanish 1, Code 1, Short 1 | [general/map.md](../lab/general/map.md) |
| 87 | Choose a single recognized spelling for small words | R2 · 41 meanings | 38/41 met all four counters and three readers. Alternatives include Code 2, Short 1 | [general/map.md](../lab/general/map.md) |
| 88 | Choose a single recognized spelling for states | R2 · 59 meanings | 41/59 met all four counters and three readers. Alternatives include Short 6, Code 5 | [general/map.md](../lab/general/map.md) |
| 89 | Choose a single recognized spelling for verbs | R2 · 69 meanings | 47/69 met all four counters and three readers. Alternatives include Short 6, Code 5, Punctuation 2, German 1 | [general/map.md](../lab/general/map.md) |
| 91 | Check disputed changes before restoring them | R2 · 30 | Four disputed compressions in the frontier. Final 4,778 vs unchecked 4,725 | [general/front-challenge.json](../lab/general/front-challenge.json) |

**What both sides remember**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 94 | Send english with matched initial inputs | R2 · 10 × 30 | 139,075 vs 1,114,180 full resends, per session 13,646–14,119 | [general/channel.json](../lab/general/channel.json) |
| 95 | Send english with short inputs on both sides | R2 · 10 × 30 | 112,998 vs 1,114,180 full resends, per session 10,873–11,625 | [general/channel.json](../lab/general/channel.json) |
| 96 | Send english with one recovery | R2 · 10 × 30 | 189,775 vs 1,114,180 full resends, per session 18,621–19,250 | [general/channel.json](../lab/general/channel.json) |
| 97 | Send ultra with matched initial inputs | R2 · 10 × 30 | 136,505 vs 1,114,180 full resends, per session 13,430–13,859 | [general/channel.json](../lab/general/channel.json) |
| 98 | Send ultra with short inputs on both sides | R2 · 10 × 30 | 107,858 vs 1,114,180 full resends, per session 10,429–11,105 | [general/channel.json](../lab/general/channel.json) |
| 99 | Send ultra with one recovery | R2 · 10 × 30 | 184,800 vs 1,114,180 full resends, per session 18,200–18,738 | [general/channel.json](../lab/general/channel.json) |
| 100 | Send r2event with matched initial inputs | R2 · 10 × 30 | 125,892 vs 1,114,180 full resends, per session 12,376–12,762 | [general/channel.json](../lab/general/channel.json) |
| 101 | Send r2event with short inputs on both sides | R2 · 10 × 30 | 86,632 vs 1,114,180 full resends, per session 8,333–8,911 | [general/channel.json](../lab/general/channel.json) |
| 102 | Send r2event with one recovery | R2 · 10 × 30 | 164,257 vs 1,114,180 full resends, per session 16,150–16,642 | [general/channel.json](../lab/general/channel.json) |
| 103 | Send front with matched initial inputs | R2 · 10 × 30 | 131,513 vs 1,114,180 full resends, per session 12,935–13,337 | [general/channel.json](../lab/general/channel.json) |
| 104 | Send front with short inputs on both sides | R2 · 10 × 30 | 97,874 vs 1,114,180 full resends, per session 9,451–10,085 | [general/channel.json](../lab/general/channel.json) |
| 105 | Send front with one recovery | R2 · 10 × 30 | 175,115 vs 1,114,180 full resends, per session 17,226–17,756 | [general/channel.json](../lab/general/channel.json) |
| 106 | Send cut1 with matched initial inputs | R2 · 10 × 30 | 133,072 vs 1,114,180 full resends, per session 13,090–13,503 | [general/channel.json](../lab/general/channel.json) |
| 107 | Send cut1 with short inputs on both sides | R2 · 10 × 30 | 100,992 vs 1,114,180 full resends, per session 9,727–10,399 | [general/channel.json](../lab/general/channel.json) |
| 108 | Send cut1 with one recovery | R2 · 10 × 30 | 178,182 vs 1,114,180 full resends, per session 17,543–18,065 | [general/channel.json](../lab/general/channel.json) |
| 109 | Send micro5 with matched initial inputs | R2 · 10 × 30 | 131,970 vs 1,114,180 full resends, per session 12,979–13,396 | [general/channel.json](../lab/general/channel.json) |
| 110 | Send micro5 with short inputs on both sides | R2 · 10 × 30 | 98,789 vs 1,114,180 full resends, per session 9,513–10,195 | [general/channel.json](../lab/general/channel.json) |
| 111 | Send micro5 with one recovery | R2 · 10 × 30 | 176,082 vs 1,114,180 full resends, per session 17,333–17,863 | [general/channel.json](../lab/general/channel.json) |
| 112 | Send final with matched initial inputs | R2 · 10 × 30 | 132,530 vs 1,114,180 full resends, per session 13,036–13,445 | [general/channel.json](../lab/general/channel.json) |
| 113 | Send final with short inputs on both sides | R2 · 10 × 30 | 99,909 vs 1,114,180 full resends, per session 9,641–10,295 | [general/channel.json](../lab/general/channel.json) |
| 114 | Send final with one recovery | R2 · 10 × 30 | 177,164 vs 1,114,180 full resends, per session 17,435–17,959 | [general/channel.json](../lab/general/channel.json) |
| 115 | Send normalSol with matched initial inputs | R2 · 10 × 30 | 147,941 vs 1,114,180 full resends, per session 14,516–15,040 | [general/channel.json](../lab/general/channel.json) |
| 116 | Send normalSol with short inputs on both sides | R2 · 10 × 30 | 130,730 vs 1,114,180 full resends, per session 12,613–13,469 | [general/channel.json](../lab/general/channel.json) |
| 117 | Send normalSol with one recovery | R2 · 10 × 30 | 207,052 vs 1,114,180 full resends, per session 20,324–21,029 | [general/channel.json](../lab/general/channel.json) |
| 118 | Send normalAstra with matched initial inputs | R2 · 10 × 30 | 144,612 vs 1,114,180 full resends, per session 14,217–14,693 | [general/channel.json](../lab/general/channel.json) |
| 119 | Send normalAstra with short inputs on both sides | R2 · 10 × 30 | 124,072 vs 1,114,180 full resends, per session 11,987–12,783 | [general/channel.json](../lab/general/channel.json) |
| 120 | Send normalAstra with one recovery | R2 · 10 × 30 | 200,532 vs 1,114,180 full resends, per session 19,757–20,354 | [general/channel.json](../lab/general/channel.json) |
| 121 | Send normalHaiku with matched initial inputs | R2 · 10 × 30 | 158,916 vs 1,114,180 full resends, per session 15,617–16,152 | [general/channel.json](../lab/general/channel.json) |
| 122 | Send normalHaiku with short inputs on both sides | R2 · 10 × 30 | 152,680 vs 1,114,180 full resends, per session 14,791–15,725 | [general/channel.json](../lab/general/channel.json) |
| 123 | Send normalHaiku with one recovery | R2 · 10 × 30 | 228,329 vs 1,114,180 full resends, per session 22,528–23,173 | [general/channel.json](../lab/general/channel.json) |
| 124 | Share an index of reusable bodies | 10 × 30 in English | 140,764 vs 1,114,180, range 13,811–14,283 | [general/sessions.json](../lab/general/sessions.json) |
| 125 | Send only changes against an agreed state | 10 × 30 in English | 168,985 vs 1,114,180, range 16,797–17,007 | [general/sessions.json](../lab/general/sessions.json) |
| 280 | Resume the same role instead of restarting | R9 paired 12 | 12/12 both, 297657 vs 288459 inputs, 1.219 vs 6.044 credits. Continued for all arms | [round9/pilot](../lab/round9/pilot) |

**Shorter views of long logs**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 134 | Read full | R3 · 10 literal × 20 | 518,147 tokens, 183/200/198 vs 183/200/198, Sol 0 up, 0 down, p=1 | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 142 | Read full view plus search | R3 · 10 literal × 20 | 14,323 tokens, **200**/**200**/**199** vs 183/200/198, Sol 2 up, 0 down, p=0.5 | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 146 | Search inline | R3 · 10 histories, N=10 | 41,242,003 vs 46,784,067 inputs in this fixed replay | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 155 | Use audit with Sol | round6 · 10 × 20 | 195 → 194, 0 up, 1 down, p=1 | [round6/RESULTS.md](../lab/round6/RESULTS.md) |
| 203 | Regrade disputes without identifying the arm | R6 · both versions | Sol 195/194 → 197/195, Astra 198/193 → 198/195. Original grades stand | [round6/DIAGNOSIS.md](../lab/round6/DIAGNOSIS.md) |

**Handing work over**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 214 | Direct | R7 · 9 team jobs | 208 vs 208 direct tokens, 2.67 messages/job, 0 lookups | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 216 | Silence on routine review | R7 · 9 team jobs | 188 vs 208 direct tokens, 2.44 messages/job, 0 lookups | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 232 | Coordinate using Normal | R7 fresh · 20 | 20/20 vs 20/20 normal, client 1,314,526 vs 1,314,526, across methods 16–20 right | [round7/fresh/RESULTS.md](../lab/round7/fresh/RESULTS.md) |
| 233 | Coordinate using Be brief | R7 fresh · 20 | 20/20 vs 20/20 normal, client 1,314,553 vs 1,314,526, across methods 16–20 right | [round7/fresh/RESULTS.md](../lab/round7/fresh/RESULTS.md) |
| 237 | Coordinate using TALK + READ | R7 fresh · 20 | 20/20 vs 20/20 normal, client 1,292,982 vs 1,314,526, across methods 16–20 right | [round7/fresh/RESULTS.md](../lab/round7/fresh/RESULTS.md) |
| 238 | Coordinate using Normal | R7 value · 20 | 20/20 vs 20/20 normal, client 1,314,526 vs 1,314,526, across methods 16–20 right | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 239 | Coordinate using Be brief | R7 value · 20 | 20/20 vs 20/20 normal, client 1,314,553 vs 1,314,526, across methods 16–20 right | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 243 | Coordinate using TALK + READ | R7 value · 20 | 20/20 vs 20/20 normal, client 1,292,982 vs 1,314,526, across methods 16–20 right | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 246 | Coordinate using Final value | R7 value · 20 | 20/20 vs 20/20 normal, client 1,317,408 vs 1,314,526, across methods 16–20 right | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 247 | Coordinate using Final value + READ | R7 value · 20 | 20/20 vs 20/20 normal, client 1,291,978 vs 1,314,526, across methods 16–20 right | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 254 | Auto-write the status | R8 dev · 12 | 2250 vs 3594 fixed tokens, 434 out and 1816 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 255 | Consume status in a script | R8 dev · 12 | 2250 vs 3594 fixed tokens, 1778 out and 472 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 256 | Share a field dictionary | R8 dev · 12 | 2870 vs 3594 fixed tokens, 1416 out and 1454 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 257 | Carry only changed status | R8 dev · 12 | 2538 vs 3594 fixed tokens, 1250 out and 1288 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 259 | Group three choices | R8 dev · 12 | 3450 vs 3594 fixed tokens, 1706 out and 1744 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 260 | Automate status at both ends | R8 dev · 12 | 906 vs 3594 fixed tokens, 434 out and 472 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 261 | Use one prefix letter | R8 dev · 12 | 86 vs 3594 fixed tokens, 24 out and 62 in | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 267 | Route by Both forms local | R8 new · 20 | 20/20 and 1.575 tokens/decision vs 41.350 normal, 4.68% of ultra | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 269 | Auto-write the status | R8 new · 20 | 3753 vs 5993 fixed tokens, 725 out and 3028 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 270 | Consume status in a script | R8 new · 20 | 3753 vs 5993 fixed tokens, 2965 out and 788 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 271 | Share a field dictionary | R8 new · 20 | 4783 vs 5993 fixed tokens, 2360 out and 2423 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 272 | Carry only changed status | R8 new · 20 | 4229 vs 5993 fixed tokens, 2083 out and 2146 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 274 | Group three choices | R8 new · 20 | 5753 vs 5993 fixed tokens, 2845 out and 2908 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 275 | Automate status at both ends | R8 new · 20 | 1513 vs 5993 fixed tokens, 725 out and 788 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 276 | Use one prefix letter | R8 new · 20 | 143 vs 5993 fixed tokens, 40 out and 103 in | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 279 | Separate a known hold from the diagnostic selection | R8 same 20 | 18 → 20 and 4.350 → 3.575 tokens/decision. Same-set diagnostic | [round8/diagnostic/RESULTS.md](../lab/round8/diagnostic/RESULTS.md) |
| 282 | Flush full queue immediately | R9 practice 12 | 30 wakes vs 30 best, 67–68 messages in tokens, 32 ticks | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 342 | Use normal agents | R9 dev · 12 | 12 vs 12 normal, 0 up, 0 down, p=1, 141,425–164,635 client tokens/job over 12 complete bills | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 347 | Send the sheets separately | R9 dev · 12 | 12 vs 12 normal, 0 up, 0 down, p=1, 92,326–115,217 client tokens/job over 12 complete bills | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 349 | Use normal agents | R9 new · 20 | 19 vs 19 normal, 0 up, 0 down, p=1, 141,300–164,863 client tokens/job over 20 complete bills | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |
| 354 | Send the sheets separately | R9 new · 20 | 20 vs 19 normal, 1 up, 0 down, p=1, 92,327–115,752 client tokens/job over 20 complete bills | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |
| 357 | Let the receiving script see its private filing sheet | R9 same 20 | 15 → 20 jobs, 739,450 vs 1,295,244 client tokens by subtraction, changed access assumed | [round9/local-replay.json](../lab/round9/local-replay.json) |
| 360 | Audit fixed positions instead of recomputing each edit | R6 · 809 edits | 745 hidden positions in one projection. With refits 662 changed and 147 remained hidden with notice | [round6/METHOD.md](../lab/round6/METHOD.md) |
| 362 | Run the order and report tests using a script alone | R8 · 20 | Requires signed source and bins at endpoints. 1.575 vs 4.350 private, correct 20 vs 18 | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 388 | Send one atlas word for 3 sheets | Astra low · 12 groups | 12/12. 21,323.4 vs 21,178.9 client tokens/group for the other interface. Maximum reply 1–1 over four counters. Used for the single-token check. | [round10/practice/RESULTS.md](../lab/round10/practice/RESULTS.md) |
| 389 | Send the A–D sequence for 3 sheets | Astra low · 12 groups | 12/12. 21,178.9 vs 21,323.4 client tokens/group for the other interface. Maximum reply 2–2 over four counters. Used in the selection test. | [round10/practice/RESULTS.md](../lab/round10/practice/RESULTS.md) |
| 390 | Send one atlas word for 5 sheets | Astra low · 12 groups | 12/12. 22,610.8 vs 21,275.2 client tokens/group for the other interface. Maximum reply 1–1 over four counters. Used for the single-token check. | [round10/practice/RESULTS.md](../lab/round10/practice/RESULTS.md) |
| 391 | Send the A–D sequence for 5 sheets | Astra low · 12 groups | 12/12. 21,275.2 vs 22,610.8 client tokens/group for the other interface. Maximum reply 3–3 over four counters. Used in the selection test. | [round10/practice/RESULTS.md](../lab/round10/practice/RESULTS.md) |
| 392 | Send one atlas word for 7 sheets | Astra low · 12 groups | 12/12. 47,145.2 vs 21,373.9 client tokens/group for the other interface. Maximum reply 1–1 over four counters. Used for the single-token check. | [round10/practice/RESULTS.md](../lab/round10/practice/RESULTS.md) |
| 393 | Send the A–D sequence for 7 sheets | Astra low · 12 groups | 12/12. 21,373.9 vs 47,145.2 client tokens/group for the other interface. Maximum reply 4–5 over four counters. Used in the selection test. | [round10/practice/RESULTS.md](../lab/round10/practice/RESULTS.md) |
| 394 | Use a normal handover as control | 20 new Astra low jobs | 18/20 vs 18/20, 100.00% of normal tokens and 100.00% of credits. 129,586–475,369 tokens/job. | [round10/new/RESULTS.md](../lab/round10/new/RESULTS.md) |
| 395 | Use Caveman ultra as control | 20 new Astra low jobs | 19/20 vs 18/20, 108.04% of normal tokens and 114.98% of credits. 140,213–511,624 tokens/job. | [round10/new/RESULTS.md](../lab/round10/new/RESULTS.md) |
| 396 | Apply the frozen two-sheet rule | 20 new Astra low jobs | 20/20 vs 18/20, 42.47% of normal tokens and 72.62% of credits. 42,514–171,716 tokens/job. Missed half credits. Retained as fallback. | [round10/new/RESULTS.md](../lab/round10/new/RESULTS.md) |
| 397 | Batch and file locally where the map exists | 20 new Astra low jobs | 20/20 vs 18/20, 19.02% of normal tokens and 43.30% of credits. 21,102–63,425 tokens/job. | [round10/new/RESULTS.md](../lab/round10/new/RESULTS.md) |
| 398 | Route two patch choices by normal handover | 10 new Astra low jobs | 10/10 vs 10/10, 100.00% of normal tokens and 100.00% of credits. 63,815–63,868 tokens/job. | [round10/review/RESULTS.md](../lab/round10/review/RESULTS.md) |
| 400 | Use a local map in place of a second model when it exists | 16 with, 4 without | 16/16 at 34,272 vs 214,659 normal tokens/job. Four private jobs remained 4/4 at 52,962 vs 140,519. Both groups use the private fallback when required. | [round10/new/RESULTS.md](../lab/round10/new/RESULTS.md) |

**When to send, and the limits**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 334 | Challenge 2 on the merged plan | R9 · 4 public traces | The scheduler requires predicting the second arrival to achieve minimum delay when batching is impossible. At tick 0, cases (3,none) and (7,none) are indistinguishable but require different optimal actions. | [round9/cloud.json](../lab/round9/cloud.json) |
| 338 | Challenge 6 on the merged plan | R9 · 4 public traces | The scheduler assumes advance knowledge of the second arrival to minimize delay. Without prediction, it cannot distinguish the first two cases at tick 0. At tick 0 both cases have only sheet a. Immediate processing sacrifices batching, waiting sacrifices minimum delay when t=7. | [round9/cloud.json](../lab/round9/cloud.json) |
| 373 | Enumerate the ordinary token vocabularies instead of sampling words | All four vocabularies | 55,622 shared forms, 22,206 visible and trimmed. Exact UTF-8 round trips | [round9/finite/alphabet.json](../lab/round9/finite/alphabet.json) |
| 375 | Rank up to seven sheets in a visible shared alphabet | 1–7 sheets | 21,844/21,844 exhaustive round trips on all four counters. No reader claim | [r9_symbols.py](../lab/r9_symbols.py) |
| 376 | Improve the two-sheet scheduler by delaying until full or forced | 14 horizons × 6 delays | Old cap matched on 24.4610%, revised cap matched on 100%. Each case included known facts and alert bits | [round9/finite/RESULTS.md](../lab/round9/finite/RESULTS.md) |
| 378 | Allow several independent slots in a request | Same cases | 44,021,909,039,521,109,203,200 plans. Clearing every pending item is above optimum by up to six tokens on 38,496,467,604,352 cases | [round9/finite/multiple.json](../lab/round9/finite/multiple.json) |
| 379 | Recompute costs by time instead of by final group | 84 horizon and delay rows | Plan counts and calibrated optimal costs agree on 84/84 rows. Startup included | [round9/finite/tick-check.json](../lab/round9/finite/tick-check.json) |

## Failed

8 rows. Clearly worse than its control in a paired test (p below 0.05).

**Shorter views of long logs**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 137 | Read plain summary | R3 · 10 literal × 20 | 7,520 tokens, 172/174/168 vs 183/200/198, Sol 1 up, 9 down, p=0.02148 | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 138 | Read drop older whole outputs | R3 · 10 literal × 20 | 2,028 tokens, 40/40/37 vs 183/200/198, Sol 0 up, 9 down, p=0.003906 | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 139 | Read view only | R3 · 10 literal × 20 | 8,606 tokens, 139/139/— vs 183/200/198, Sol 1 up, 9 down, p=0.02148 | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 140 | Read plain summary plus same search | R3 · 10 literal × 20 | 13,237 tokens, 180/190/— vs 183/200/198, Sol 1 up, 8 down, p=0.03906 | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 152 | Use focus with Astra | round5 · 10 × 20 | 194 → 171, 0 up, 8 down, p=0.007812 | [round5/RESULTS.md](../lab/round5/RESULTS.md) |

**Handing work over**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 346 | Wake to verify a machine report | R9 dev · 12 | 6 vs 12 normal, 0 up, 6 down, p=0.03125, 92,399–161,226 client tokens/job over 12 complete bills | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 348 | Use human-written reports | R9 dev · 12 | 3 vs 12 normal, 0 up, 9 down, p=0.003906, 72,433–165,161 client tokens/job over 12 complete bills | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 355 | Use human-written reports with a new explicit three-line contract after mixed replies | R9 new · 20 | 12 vs 19 normal, 0 up, 7 down, p=0.01562, 95,422–164,595 client tokens/job over 20 complete bills | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |

## Not decided

264 rows. Too few jobs, only the size was measured, or no control. This is not a no.

**Words and symbols**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 2 | Minify the JSON | First 40 records | 1893–1903 vs 1030–1042 over two counters, 399–400/400 · +3,096 units* | [STRUCTURED.md](../lab/STRUCTURED.md) |
| 3 | Put the records in TOON | First 40 records | 1034–1038 vs 1030–1042 over two counters, 400/400 both · +3,096 units* | [STRUCTURED.md](../lab/STRUCTURED.md) |
| 6 | Use ordinary Sol prose (normalSol) | R2 · 30 handovers | 6,357 vs 5,180 ultra, four counters 6,357–6,774, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 7 | Use ordinary Astra prose (normalAstra) | R2 · 30 handovers | 6,009 vs 5,180 ultra, four counters 6,009–6,439, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 8 | Use ordinary Haiku prose (normalHaiku) | R2 · 30 handovers | 7,477 vs 5,180 ultra, four counters 7,477–7,901, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 11 | Use classical Chinese ultra (wenyan-ultra) | R2 · 30 handovers | 6,661 vs 5,180 ultra, four counters 5,942–9,270, correct 150/150/142 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 12 | Serialize the whole message as JSON (json) | R2 · 30 handovers | 9,935 vs 5,180 ultra, four counters 9,935–10,759, correct 150/150/150 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 13 | Serialize the message in TOON (toon) | R2 · 30 handovers | 8,177 vs 5,180 ultra, four counters 8,177–8,530, correct 149/150/143 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 15 | Mark relations in ASCII (ascii) | R2 · 30 handovers | 6,840 vs 5,180 ultra, four counters 6,840–7,162, correct 147/150/145 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 16 | Use a Chinese base (chinese) | R2 · 30 handovers | 8,950 vs 5,180 ultra, four counters 7,375–11,503, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 17 | Mix scripts by measured cost (mixed) | R2 · 30 handovers | 6,825 vs 5,180 ultra, four counters 6,825–7,129, correct 147/150/147 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 18 | Group claims by role (group) | R2 · 30 handovers | 6,534 vs 5,180 ultra, four counters 6,534–6,802, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 19 | Transpose repeated roles into columns (column) | R2 · 30 handovers | 6,591 vs 5,180 ultra, four counters 6,591–6,899, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 20 | Declare reused names once (alias) | R2 · 30 handovers | 6,833 vs 5,180 ultra, four counters 6,833–7,137, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 21 | Reuse whole phrases (phrase) | R2 · 30 handovers | 6,833 vs 5,180 ultra, four counters 6,833–7,137, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 22 | Fix the role order (slots) | R2 · 30 handovers | 6,289 vs 5,180 ultra, four counters 6,289–6,627, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 23 | Sparse inequalities from the original (r2slots) | R2 · 30 handovers | 4,210 vs 5,180 ultra, four counters 4,210–4,499, correct 150/150 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 24 | Group by entity from the original (r2entity) | R2 · 30 handovers | 4,387 vs 5,180 ultra, four counters 4,387–4,677, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 25 | Algebraic relations from the original (r2math) | R2 · 30 handovers | 4,418 vs 5,180 ultra, four counters 4,418–4,697, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 26 | Local abbreviations from the original (r2local) | R2 · 30 handovers | 4,572 vs 5,180 ultra, four counters 4,572–4,862, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 27 | Multilingual words from the original (r2poly) | R2 · 30 handovers | 5,014 vs 5,180 ultra, four counters 4,730–6,033, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 28 | Delete connectives from the original (r2plain) | R2 · 30 handovers | 4,561 vs 5,180 ultra, four counters 4,561–4,856, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 29 | Chronological events from the original (r2event) | R2 · 30 handovers | 4,095 vs 5,180 ultra, four counters 4,095–4,388, correct 149/150 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 30 | Factor common conditions from the original (r2decision) | R2 · 30 handovers | 4,346 vs 5,180 ultra, four counters 4,346–4,633, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 31 | Shorten words (uwords) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 32 | Replace phrases (uphrases) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 33 | Fold digits (udigits) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 34 | Shorten units (uunits) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 35 | Use logical symbols (ulogic) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 36 | Shorten verbs (uverbs) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 37 | Take greedy savings (ugreedy) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 38 | Search neighboring replacements (ujoint) | R2 · 30 handovers | 5,180 vs 5,180 ultra, four counters 5,180–5,615, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 39 | Delete redundant words (cut0) | R2 · 30 handovers | 5,163 vs 5,180 ultra, four counters 5,163–5,598, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 40 | Use equations (cut1) | R2 · 30 handovers | 4,828 vs 5,180 ultra, four counters 4,828–5,256, correct 150/150 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 41 | Use short English and digits (cut2) | R2 · 30 handovers | 4,988 vs 5,180 ultra, four counters 4,988–5,421, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 42 | Allow multilingual choices (cut3) | R2 · 30 handovers | 4,927 vs 5,180 ultra, four counters 4,927–5,360, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 43 | Leave implied material out (cut4) | R2 · 30 handovers | 4,928 vs 5,180 ultra, four counters 4,928–5,357, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 44 | Minimize across clause boundaries (cut5) | R2 · 30 handovers | 5,039 vs 5,180 ultra, four counters 5,039–5,469, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 45 | Group common subjects (cut6) | R2 · 30 handovers | 5,009 vs 5,180 ultra, four counters 5,009–5,437, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 46 | Organize around prerequisites (cut7) | R2 · 30 handovers | 4,909 vs 5,180 ultra, four counters 4,909–5,337, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 47 | Join the best reductions (front) | R2 · 30 handovers | 4,665 vs 5,180 ultra, four counters 4,665–5,092, correct 150/150 of 150 · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 48 | Sparse inequalities from ultra (rUslots) | R2 · 30 handovers | 5,163 vs 5,180 ultra, four counters 5,163–5,598, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 49 | Group by entity from ultra (rUentity) | R2 · 30 handovers | 4,744 vs 5,180 ultra, four counters 4,744–5,177, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 50 | Algebraic relations from ultra (rUmath) | R2 · 30 handovers | 4,851 vs 5,180 ultra, four counters 4,851–5,282, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 51 | Local abbreviations from ultra (rUlocal) | R2 · 30 handovers | 4,855 vs 5,180 ultra, four counters 4,855–5,287, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 52 | Multilingual words from ultra (rUpoly) | R2 · 30 handovers | 4,888 vs 5,180 ultra, four counters 4,888–5,320, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 53 | Delete connectives from ultra (rUplain) | R2 · 30 handovers | 4,973 vs 5,180 ultra, four counters 4,973–5,405, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 54 | Chronological events from ultra (rUevent) | R2 · 30 handovers | 4,931 vs 5,180 ultra, four counters 4,931–5,364, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 55 | Factor common conditions from ultra (rUdecision) | R2 · 30 handovers | 4,875 vs 5,180 ultra, four counters 4,875–5,302, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 56 | Minimize the worst count in wave3 (wave3a) | R2 · 30 handovers | 4,665 vs 5,180 ultra, four counters 4,665–5,092, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 57 | Minimize total cost in wave3 (wave3b) | R2 · 30 handovers | 4,663 vs 5,180 ultra, four counters 4,663–5,091, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 58 | Minimize the worst ratio in wave3 (wave3c) | R2 · 30 handovers | 4,666 vs 5,180 ultra, four counters 4,666–5,094, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 59 | Exclude regressions in wave3 (wave3d) | R2 · 30 handovers | 4,665 vs 5,180 ultra, four counters 4,665–5,092, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 60 | Favor o200k in wave3 (wave3e) | R2 · 30 handovers | 4,662 vs 5,180 ultra, four counters 4,662–5,091, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 61 | Favor cl100k in wave3 (wave3f) | R2 · 30 handovers | 4,663 vs 5,180 ultra, four counters 4,663–5,091, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 62 | Favor Qwen in wave3 (wave3g) | R2 · 30 handovers | 4,663 vs 5,180 ultra, four counters 4,663–5,091, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 63 | Favor DeepSeek in wave3 (wave3h) | R2 · 30 handovers | 4,671 vs 5,180 ultra, four counters 4,671–5,101, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 64 | Minimize the worst count in micro4 (micro4a) | R2 · 30 handovers | 4,731 vs 5,180 ultra, four counters 4,731–5,161, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 65 | Minimize total cost in micro4 (micro4b) | R2 · 30 handovers | 4,729 vs 5,180 ultra, four counters 4,729–5,158, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 66 | Minimize the worst ratio in micro4 (micro4c) | R2 · 30 handovers | 4,730 vs 5,180 ultra, four counters 4,730–5,160, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 67 | Exclude regressions in micro4 (micro4d) | R2 · 30 handovers | 4,729 vs 5,180 ultra, four counters 4,729–5,159, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 68 | Favor o200k in micro4 (micro4e) | R2 · 30 handovers | 4,731 vs 5,180 ultra, four counters 4,731–5,161, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 69 | Favor cl100k in micro4 (micro4f) | R2 · 30 handovers | 4,731 vs 5,180 ultra, four counters 4,731–5,161, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 70 | Favor Qwen in micro4 (micro4g) | R2 · 30 handovers | 4,731 vs 5,180 ultra, four counters 4,731–5,161, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 71 | Favor DeepSeek in micro4 (micro4h) | R2 · 30 handovers | 4,731 vs 5,180 ultra, four counters 4,731–5,161, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 72 | Take the fourth frontier (micro4) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 73 | Minimize the worst count in micro5 (micro5a) | R2 · 30 handovers | 4,725 vs 5,180 ultra, four counters 4,725–5,154, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 74 | Minimize total cost in micro5 (micro5b) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 75 | Minimize the worst ratio in micro5 (micro5c) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 76 | Exclude regressions in micro5 (micro5d) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 77 | Favor o200k in micro5 (micro5e) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 78 | Favor cl100k in micro5 (micro5f) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 79 | Favor Qwen in micro5 (micro5g) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 80 | Favor DeepSeek in micro5 (micro5h) | R2 · 30 handovers | 4,726 vs 5,180 ultra, four counters 4,726–5,155, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 81 | Take the fifth frontier (micro5) | R2 · 30 handovers | 4,725 vs 5,180 ultra, four counters 4,725–5,154, size only · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |
| 90 | Remove one statement at a time | R2 · 507 deletions | 71 changed a decision, 68 lost a correct one. Marginal redundancy does not imply joint safety · +3,106 units* | [general/drops.json](../lab/general/drops.json) |
| 93 | Use language model surprise as a floor | R2 · 30 | 9.394 bits per sampled token, 2,764 indicative symbols vs 4,778 measured. No zero-error guarantee · +3,106 units* | [general/TABLE.md](../lab/general/TABLE.md) |

**Shorter views of long logs**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 126 | Serve the edges view and literal fetches | R3 · 10 | 18,516 vs 518,147, range 1,783–2,011 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 127 | Serve the errors view and literal fetches | R3 · 10 | 16,301 vs 518,147, range 1,610–1,657 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 128 | Serve the outline view and literal fetches | R3 · 10 | 14,323 vs 518,147, range 1,401–1,462 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 129 | Serve the diff view and literal fetches | R3 · 10 | 19,904 vs 518,147, range 1,942–2,104 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 130 | Serve the tables view and literal fetches | R3 · 10 | 19,026 vs 518,147, range 1,855–2,008 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 131 | Serve the timeline view and literal fetches | R3 · 10 | 18,599 vs 518,147, range 1,812–1,965 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 132 | Serve the hybrid view and literal fetches | R3 · 10 | 19,026 vs 518,147, range 1,855–2,008 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 133 | Serve the indexed view and literal fetches | R3 · 10 | 15,492 vs 518,147, range 1,515–1,579 · +3,126 units* | [context3/screen.json](../lab/context3/screen.json) |
| 135 | Read caveman ultra on entire history | R3 · 10 literal × 20 | 13,204 tokens, 187/190/187 vs 183/200/198, Sol 2 up, 7 down, p=0.1797 · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 136 | Read toon tables only | R3 · 10 literal × 20 | 473,199 tokens, 197/200/200 vs 183/200/198, Sol 2 up, 3 down, p=1 · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 141 | Read view matched to actual summary length plus search | R3 · 10 literal × 20 | 13,241 tokens, 196/197/— vs 183/200/198, Sol 1 up, 2 down, p=1 · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 143 | Retrieve without literal anchors for Sol | R3 · 10 unseen × 20 | 196 → 172 correct, 515,877 → 110,063 tokens, 167 / 14 lookups/misses · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 144 | Retrieve without literal anchors for Astra | R3 · 10 unseen × 20 | 199 → 192 correct, 515,727 → 68,280 tokens, 162 / 31 lookups/misses · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 145 | Retrieve without literal anchors for Haiku | R3 · 10 unseen × 20 | 169 → 151 correct, 515,906 → 128,236 tokens, 173 / 31 lookups/misses · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 147 | Fetch a batch per history | R3 · 10 histories, N=10 | 44,976,953 vs 46,784,067 inputs in this fixed replay · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 148 | Wake a model for every lookup | R3 · 10 histories, N=10 | 93,531,303 vs 46,784,067 inputs in this fixed replay · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |
| 149 | Use notes with Sol | round4 · 10 × 20 | 194 → 191, 1 up, 5 down, p=0.2188 · +3,126 units* | [round4/RESULTS.md](../lab/round4/RESULTS.md) |
| 150 | Use notes with Astra | round4 · 10 × 20 | 194 → 195, 1 up, 0 down, p=1 · +3,126 units* | [round4/RESULTS.md](../lab/round4/RESULTS.md) |
| 151 | Use focus with Sol | round5 · 10 × 20 | 179 → 171, 2 up, 7 down, p=0.1797 · +3,126 units* | [round5/RESULTS.md](../lab/round5/RESULTS.md) |
| 153 | Use ledger with Sol | round5/second · 10 × 20 | 196 → 185, 1 up, 3 down, p=0.625 · +3,126 units* | [round5/second/RESULTS.md](../lab/round5/second/RESULTS.md) |
| 154 | Use ledger with Astra | round5/second · 10 × 20 | 199 → 192, 0 up, 2 down, p=0.5 · +3,126 units* | [round5/second/RESULTS.md](../lab/round5/second/RESULTS.md) |
| 156 | Use audit with Astra | round6 · 10 × 20 | 198 → 193, 0 up, 4 down, p=0.125 · +3,126 units* | [round6/RESULTS.md](../lab/round6/RESULTS.md) |
| 157 | Select by shortest complete commands first | R5 · old R4 × 200 | 183 vs 194, 25,045 tokens. Many decisions fit in small transactions. One long table can lose all its evidence. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 158 | Select by grammatical sentences | R5 · old R4 × 200 | 102 vs 194, 42,092 tokens. Historical prose consumes the budget while terse measurements disappear. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 159 | Select by two hops along shared names | R5 · old R4 × 200 | 125 vs 194, 19,153 tokens. Entity links reach related records but rules without names are hard to recover. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 160 | Select by median deviations by column | R5 · old R4 × 200 | 136 vs 194, 21,003 tokens. Extreme values stand out. Ordinary values that determine a threshold are easy to lose. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 161 | Select by changes between command versions | R5 · old R4 × 200 | 190 vs 194, 24,726 tokens. Strongest of these eight. Updates keep revisions visible, but unique large commands may still be dropped. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 162 | Select by marginal deflate cost | R5 · old R4 × 200 | 181 vs 194, 46,876 tokens. Rare text survives, including irrelevant high-entropy records. Highest cost on R4. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 163 | Select by greedy cover of query words and pairs | R5 · old R4 × 200 | 96 vs 194, 18,120 tokens. Cheapest on R4. Covering every term fails to supply complete premises. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 164 | Select by subtract recurring layouts | R5 · old R4 × 200 | 182 vs 194, 25,782 tokens. Keeps unique rows. It can still hide an unusual number inside a common layout. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 165 | Select by frozen focus | R5 · old R4 × 200 | 195 vs 194, 26,667 tokens. Good on known jobs, yet joins failed on new jobs. · +3,126 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 166 | Reconstruction and two repairs | R5 · 40 | 37/40, 328,342 setup + 50,819 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 167 | Rendered pages plus names and numbers | R5 · 40 | 39/40, 0 setup + 58,651 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 168 | Same names and numbers without pages | R5 · 40 | 35/40, 0 setup + 49,515 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 169 | Contents, lookup program, then answer | R5 · 40 | 38/40, 0 setup + 98,281 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 170 | Ten contemporaneous notes and brief | R5 · 40 | 22/40, 0 setup + 48,398 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 171 | Predict questions, give sourced answers | R5 · 40 | 39/40, 117,786 setup + 50,360 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 172 | Packed evidence as text | R5 · 40 | 38/40, 0 setup + 51,184 reading. Across these methods 22–39 correct · +3,134 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 173 | Read Most recent lines | R5 · old R4 × 200 | 68 vs 194 and 37,814 vs 357,505 tokens · +3,126 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 174 | Read BM25 | R5 · old R4 × 200 | 145 vs 194 and 36,164 vs 357,505 tokens · +3,126 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 175 | Read Caveman ultra | R5 · old R4 × 200 | 169 vs 194 and 7,334 vs 357,505 tokens · +3,126 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 176 | Read Plain model summary | R5 · old R4 × 200 | 192 vs 194 and 17,266 vs 357,505 tokens · +3,126 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 177 | Read Focus | R5 · old R4 × 200 | 196 vs 194 and 26,667 vs 357,505 tokens · +3,126 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 178 | Select full evidence | R5 · R3a/R3b/R4 | Visible terms and size 518,147 · 100.0%, 510,371 · 100.0%, 357,505 · 100.0% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 179 | Select tail evidence | R5 · R3a/R3b/R4 | Visible terms and size 54,446 · 48.7%, 61,133 · 29.4%, 37,814 · 25.2% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 180 | Select bm25 evidence | R5 · R3a/R3b/R4 | Visible terms and size 46,562 · 78.5%, 29,471 · 91.1%, 36,164 · 90.5% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 181 | Select summary evidence | R5 · R3a/R3b/R4 | Visible terms and size 7,520 · 73.9%, —, 17,266 · 90.4% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 182 | Select ultra evidence | R5 · R3a/R3b/R4 | Visible terms and size 13,204 · 90.0%, —, 7,334 · 74.7% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 183 | Select edges evidence | R5 · R3a/R3b/R4 | Visible terms and size 64,058 · 78.9%, 40,457 · 88.3%, 34,987 · 96.8% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 184 | Select query evidence | R5 · R3a/R3b/R4 | Visible terms and size 59,685 · 85.4%, 34,485 · 90.7%, 23,948 · 92.1% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 185 | Select expand evidence | R5 · R3a/R3b/R4 | Visible terms and size 62,652 · 90.8%, 42,152 · 94.3%, 26,585 · 95.8% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 186 | Select state evidence | R5 · R3a/R3b/R4 | Visible terms and size 64,031 · 72.8%, 38,230 · 93.8%, 30,089 · 74.8% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 187 | Select arrival evidence | R5 · R3a/R3b/R4 | Visible terms and size 63,979 · 89.3%, 41,040 · 89.2%, 34,618 · 98.4% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 188 | Select shape evidence | R5 · R3a/R3b/R4 | Visible terms and size 77,811 · 90.4%, 50,797 · 96.0%, 26,161 · 97.7% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 189 | Select combined evidence | R5 · R3a/R3b/R4 | Visible terms and size 77,554 · 90.4%, 52,768 · 96.4%, 26,433 · 98.1% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 190 | Select focus evidence | R5 · R3a/R3b/R4 | Visible terms and size 78,067 · 90.4%, 52,328 · 95.5%, 26,667 · 98.1% vs complete input · +3,106 units* | [round5/DEVELOPMENT.md](../lab/round5/DEVELOPMENT.md) |
| 195 | Merge equivalent orders | R5 · 20 questions | 13390 evidence tokens, 239–13,390 over the three prototypes · +3,136 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 197 | Keep only facts necessary for the decision | R5 · 20 questions | 325 evidence tokens, 239–13,390 over the three prototypes · +3,136 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 200 | Keep the smallest contrasting witnesses | R5 · 20 questions | 239 evidence tokens, 239–13,390 over the three prototypes · +3,136 units* | [round5/RACE.md](../lab/round5/RACE.md) |
| 202 | Use one symmetric precision instruction | R6 second set | Stopped. Incomplete, no estimate. Run a new 10-history set for the original gate · +3,136 units* | [round6/DIAGNOSIS.md](../lab/round6/DIAGNOSIS.md) |
| 341 | Merge the warning and review roles | R9 · 5 alerts | 4/5 vs 5/5 separate. One reply repeated protective prose inside the code. Keep separate · +3,131 units* | [round9/choice.json](../lab/round9/choice.json) |
| 364 | Pay for an extra reader request on every hidden value | R3 · ten contexts | 93.53M vs 41.24M inline on the fixed replay · +3,126 units* | [context3/RESULTS.md](../lab/context3/RESULTS.md) |

**Handing work over**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 204 | Only changes | R7 · 3 examples | 50 setup plus 29 outputs, range 11–93. Removed extra score details but repeated a completed check. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 205 | Point to evidence | R7 · 3 examples | 51 setup plus 53 outputs, range 11–93. A reference can take longer than the answer itself. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 206 | Requested shape | R7 · 3 examples | 54 setup plus 16 outputs, range 11–93. Returned the name and configuration value directly. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 207 | Fixed openings | R7 · 3 examples | 57 setup plus 27 outputs, range 11–93. Some openings added a word without changing the decision. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 208 | Reuse shared names | R7 · 3 examples | 46 setup plus 12 outputs, range 11–93. Good for a replacement value. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 209 | Short work notes | R7 · 3 examples | 54 setup plus 11 outputs, range 11–93. Left just the next operation. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 210 | Ready-to-use fragment | R7 · 3 examples | 50 setup plus 11 outputs, range 11–93. Matched the shortest outputs with a smaller prompt. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 211 | State the alternative branch | R7 · 3 examples | 49 setup plus 93 outputs, range 11–93. Added speculative contingencies to simple answers. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 212 | Phrase it as an acceptance test | R7 · 3 examples | 51 setup plus 73 outputs, range 11–93. Restated the task as a check. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 213 | Add a reopening condition | R7 · 3 examples | 49 setup plus 47 outputs, range 11–93. Repeated conditions on settled questions. · +3,133 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 215 | Board and handle | R7 · 9 team jobs | 268 vs 208 direct tokens, 2.67 messages/job, 24 lookups · +3,127 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 217 | Guess, then correct | R7 · 9 team jobs | 268 vs 208 direct tokens, 2.22 messages/job, 0 lookups · +3,127 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 218 | Agree a check | R7 · 9 team jobs | 218 vs 208 direct tokens, 2.44 messages/job, 0 lookups · +3,127 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 219 | Wake once for two workers | R7 · 9 team jobs | 214 vs 208 direct tokens, 2.33 messages/job, 0 lookups · +3,127 units* | [round7/IDEAS.md](../lab/round7/IDEAS.md) |
| 220 | Coordinate using Normal | R7 dev · 15 | 6/15 vs 6/15 normal, client 1,104,788 vs 1,104,788, across methods 6–10 right · +3,121 units* | [round7/dev/RESULTS.md](../lab/round7/dev/RESULTS.md) |
| 221 | Coordinate using Be brief | R7 dev · 15 | 7/15 vs 6/15 normal, client 1,009,739 vs 1,104,788, across methods 6–10 right · +3,121 units* | [round7/dev/RESULTS.md](../lab/round7/dev/RESULTS.md) |
| 222 | Coordinate using Caveman full | R7 dev · 15 | 7/15 vs 6/15 normal, client 1,086,488 vs 1,104,788, across methods 6–10 right · +3,121 units* | [round7/dev/RESULTS.md](../lab/round7/dev/RESULTS.md) |
| 223 | Coordinate using Caveman ultra | R7 dev · 15 | 7/15 vs 6/15 normal, client 1,086,408 vs 1,104,788, across methods 6–10 right · +3,121 units* | [round7/dev/RESULTS.md](../lab/round7/dev/RESULTS.md) |
| 224 | Coordinate using WJNscript TALK | R7 dev · 15 | 10/15 vs 6/15 normal, client 1,060,876 vs 1,104,788, across methods 6–10 right · +3,121 units* | [round7/dev/RESULTS.md](../lab/round7/dev/RESULTS.md) |
| 225 | Coordinate using TALK + READ | R7 dev · 15 | 7/15 vs 6/15 normal, client 1,040,058 vs 1,104,788, across methods 6–10 right · +3,121 units* | [round7/dev/RESULTS.md](../lab/round7/dev/RESULTS.md) |
| 226 | Coordinate using Normal | R7 matched · 15 | 9/15 vs 9/15 normal, client 1,033,186 vs 1,033,186, across methods 9–13 right · +3,121 units* | [round7/matched/RESULTS.md](../lab/round7/matched/RESULTS.md) |
| 227 | Coordinate using Be brief | R7 matched · 15 | 10/15 vs 9/15 normal, client 985,914 vs 1,033,186, across methods 9–13 right · +3,121 units* | [round7/matched/RESULTS.md](../lab/round7/matched/RESULTS.md) |
| 228 | Coordinate using Caveman full | R7 matched · 15 | 10/15 vs 9/15 normal, client 1,060,868 vs 1,033,186, across methods 9–13 right · +3,121 units* | [round7/matched/RESULTS.md](../lab/round7/matched/RESULTS.md) |
| 229 | Coordinate using Caveman ultra | R7 matched · 15 | 10/15 vs 9/15 normal, client 1,060,675 vs 1,033,186, across methods 9–13 right · +3,121 units* | [round7/matched/RESULTS.md](../lab/round7/matched/RESULTS.md) |
| 230 | Coordinate using WJNscript TALK | R7 matched · 15 | 13/15 vs 9/15 normal, client 989,170 vs 1,033,186, across methods 9–13 right · +3,121 units* | [round7/matched/RESULTS.md](../lab/round7/matched/RESULTS.md) |
| 231 | Coordinate using TALK + READ | R7 matched · 15 | 10/15 vs 9/15 normal, client 970,165 vs 1,033,186, across methods 9–13 right · +3,121 units* | [round7/matched/RESULTS.md](../lab/round7/matched/RESULTS.md) |
| 234 | Coordinate using Caveman full | R7 fresh · 20 | 18/20 vs 20/20 normal, client 1,414,399 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/fresh/RESULTS.md](../lab/round7/fresh/RESULTS.md) |
| 235 | Coordinate using Caveman ultra | R7 fresh · 20 | 16/20 vs 20/20 normal, client 1,414,389 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/fresh/RESULTS.md](../lab/round7/fresh/RESULTS.md) |
| 236 | Coordinate using WJNscript TALK | R7 fresh · 20 | 19/20 vs 20/20 normal, client 1,342,696 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/fresh/RESULTS.md](../lab/round7/fresh/RESULTS.md) |
| 240 | Coordinate using Caveman full | R7 value · 20 | 18/20 vs 20/20 normal, client 1,414,399 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 241 | Coordinate using Caveman ultra | R7 value · 20 | 16/20 vs 20/20 normal, client 1,414,389 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 242 | Coordinate using WJNscript TALK | R7 value · 20 | 19/20 vs 20/20 normal, client 1,342,696 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 244 | Coordinate using One deletion | R7 value · 20 | 19/20 vs 20/20 normal, client 1,317,972 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 245 | Coordinate using One deletion + READ | R7 value · 20 | 19/20 vs 20/20 normal, client 1,292,536 vs 1,314,526, across methods 16–20 right · +3,116 units* | [round7/value/RESULTS.md](../lab/round7/value/RESULTS.md) |
| 248 | Route by Normal | R8 dev · 12 | 12/12 and 50.708 tokens/decision vs 50.708 normal, 178.97% of ultra · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 249 | Route by Be brief | R8 dev · 12 | 12/12 and 26.125 tokens/decision vs 50.708 normal, 92.21% of ultra · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 250 | Route by Caveman ultra | R8 dev · 12 | 12/12 and 28.333 tokens/decision vs 50.708 normal, 100.00% of ultra · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 251 | Route by WJNscript 8 | R8 dev · 12 | 12/12 and 3.583 tokens/decision vs 50.708 normal, 12.65% of ultra · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 252 | Route by Both forms local | R8 dev · 12 | 11/12 and 1.583 tokens/decision vs 50.708 normal, 5.59% of ultra · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 253 | Pass all sentences | R8 dev · 12 | 3594 vs 3594 fixed tokens, 1778 out and 1816 in · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 258 | Use a free end for a correct prediction | R8 dev · 12 | 3210 vs 3594 fixed tokens, 1586 out and 1624 in · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 262 | Permit framed silence | R8 dev · 12 | 84 vs 3594 fixed tokens, 23 out and 61 in · +3,124 units* | [round8/dev/RESULTS.md](../lab/round8/dev/RESULTS.md) |
| 263 | Route by Normal | R8 new · 20 | 19/20 and 41.350 tokens/decision vs 41.350 normal, 122.88% of ultra · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 264 | Route by Be brief | R8 new · 20 | 19/20 and 31.650 tokens/decision vs 41.350 normal, 94.06% of ultra · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 265 | Route by Caveman ultra | R8 new · 20 | 19/20 and 33.650 tokens/decision vs 41.350 normal, 100.00% of ultra · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 266 | Route by WJNscript 8 | R8 new · 20 | 18/20 and 4.350 tokens/decision vs 41.350 normal, 12.93% of ultra · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 268 | Pass all sentences | R8 new · 20 | 5993 vs 5993 fixed tokens, 2965 out and 3028 in · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 273 | Use a free end for a correct prediction | R8 new · 20 | 5339 vs 5993 fixed tokens, 2638 out and 2701 in · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 277 | Permit framed silence | R8 new · 20 | 135 vs 5993 fixed tokens, 36 out and 99 in · +3,116 units* | [round8/new/RESULTS.md](../lab/round8/new/RESULTS.md) |
| 281 | Offline interval packing | R9 practice 12 | 30 wakes vs 30 best, 67–68 messages in tokens, 27 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 283 | One code at deadline | R9 practice 12 | 30 wakes vs 30 best, 67–68 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 284 | Warning with receiver expansion | R9 practice 12 | 30 wakes vs 30 best, 146–158 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 285 | Warning with sender reduction | R9 practice 12 | 30 wakes vs 30 best, 146–158 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 286 | Warning with full names | R9 practice 12 | 30 wakes vs 30 best, 225–249 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 287 | Two-sided joint coding | R9 practice 12 | 35 wakes vs 30 best, 67–68 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 288 | Concatenate sheet codes | R9 practice 12 | 35 wakes vs 30 best, 85–86 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 289 | Batch positional text | R9 practice 12 | 35 wakes vs 30 best, 199–200 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 290 | Batch names | R9 practice 12 | 35 wakes vs 30 best, 225–249 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 291 | Urgent desk, eager filing | R9 practice 12 | 48 wakes vs 30 best, 85–86 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 292 | Bundle register verification | R9 practice 12 | 50 wakes vs 30 best, 1518–1756 messages in tokens, 47 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 293 | One letter per sheet | R9 practice 12 | 53 wakes vs 30 best, 85–86 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 294 | Receiver expands a letter | R9 practice 12 | 53 wakes vs 30 best, 152–163 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 295 | Sender uses names, relay packs | R9 practice 12 | 53 wakes vs 30 best, 152–163 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 296 | Shared alternatives, transmit positions | R9 practice 12 | 53 wakes vs 30 best, 181–182 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 297 | Consume register locally | R9 practice 12 | 53 wakes vs 30 best, 219–240 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 298 | React only to failed test | R9 practice 12 | 56 wakes vs 30 best, 543–618 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 299 | Transmit positional register | R9 practice 12 | 77 wakes vs 30 best, 603–842 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 300 | Machine writes, human verifies | R9 practice 12 | 77 wakes vs 30 best, 1511–1750 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 301 | Reconstruct from diff | R9 practice 12 | 77 wakes vs 30 best, 2783–3260 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 302 | Transmit keyed object | R9 practice 12 | 77 wakes vs 30 best, 3483–3980 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 303 | Copy source prose | R9 practice 12 | 77 wakes vs 30 best, 34793–37160 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 304 | One message per field | R9 practice 12 | 101 wakes vs 30 best, 133–134 messages in tokens, 0 ticks · +3,124 units* | [round9/SEARCH.md](../lab/round9/SEARCH.md) |
| 343 | Ask for brevity | R9 dev · 12 | 11 vs 12 normal, 0 up, 1 down, p=1, 141,357–164,585 client tokens/job over 11 complete bills · +3,124 units* | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 344 | Use ultra | R9 dev · 12 | 10 vs 12 normal, 0 up, 2 down, p=0.5, 151,955–177,093 client tokens/job over 12 complete bills · +3,124 units* | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 345 | Batch private choices | R9 dev · 12 | 12 vs 12 normal, 0 up, 0 down, p=1, 46,410–115,202 client tokens/job over 11 complete bills · +3,124 units* | [round9/dev/RESULTS.md](../lab/round9/dev/RESULTS.md) |
| 350 | Ask for brevity | R9 new · 20 | 17 vs 19 normal, 0 up, 2 down, p=0.5, 141,313–164,974 client tokens/job over 20 complete bills · +3,116 units* | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |
| 351 | Use ultra | R9 new · 20 | 15 vs 19 normal, 0 up, 4 down, p=0.125, 151,952–177,097 client tokens/job over 20 complete bills · +3,116 units* | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |
| 352 | Batch private choices | R9 new · 20 | 15 vs 19 normal, 1 up, 5 down, p=0.2188, 46,394–115,204 client tokens/job over 20 complete bills · +3,116 units* | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |
| 353 | Wake to verify a machine report with a new end-of-input flush and unseen subjects | R9 new · 20 | 15 vs 19 normal, 0 up, 4 down, p=0.125, 92,310–161,194 client tokens/job over 20 complete bills · +3,116 units* | [round9/new/RESULTS.md](../lab/round9/new/RESULTS.md) |
| 356 | Normalize whitespace in the destination | R9 same 20 | 15 → 17 jobs. Three substantive filing errors still remain · +3,116 units* | [round9/local-replay.json](../lab/round9/local-replay.json) |
| 361 | Fetch flagged questions together in one turn | R6 · 2 × 200 | 14.07–14.47% of exchange. Score includes all lookups, no separate causal estimate · +3,126 units* | [round6/METHOD.md](../lab/round6/METHOD.md) |
| 380 | Check the five filing errors using the same inputs on Astra low | Same 20 only | Sol 15 vs Astra 20, 5 gains and 0 losses, p=0.0625. Cloud environment changed too · +3,116 units* | [round9/astra/diagnose/RESULTS.md](../lab/round9/astra/diagnose/RESULTS.md) |
| 381 | Use the ordinary baseline on Astra low | 20 new invented projects | 20 vs 20 normal, 0 up, 0 down, p=1. 40.825 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 382 | Ask for brevity on Astra low | 20 new invented projects | 19 vs 20 normal, 0 up, 1 down, p=1. 37.600 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 383 | Use ultra on Astra low | 20 new invented projects | 19 vs 20 normal, 0 up, 1 down, p=1. 38.650 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 384 | Batch decisions on Astra low | 20 new invented projects | 20 vs 20 normal, 0 up, 0 down, p=1. 1.350 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 385 | Revisit verification with a new model on Astra low | 20 new invented projects | 20 vs 20 normal, 0 up, 0 down, p=1. 28.100 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 386 | Send separately on Astra low | 20 new invented projects | 20 vs 20 normal, 0 up, 0 down, p=1. 1.750 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 387 | Revisit manual report formatting with a new model on Astra low | 20 new invented projects | 16 vs 20 normal, 0 up, 4 down, p=0.125. 41.513 tokens/handover. No usable client bill · +3,116 units* | [round9/astra/fresh/RESULTS.md](../lab/round9/astra/fresh/RESULTS.md) |
| 399 | Let the receiving program apply selected catalog patches | 10 new Astra low jobs | 10/10 vs 10/10, 67.33% of normal tokens and 55.81% of credits. 42,962–43,017 tokens/job. Both half-bill conditions missed. All checks passed. For a five-point difference plan +3,126 units*. | [round10/review/RESULTS.md](../lab/round10/review/RESULTS.md) |
| 401 | Check action reliability on seven fresh sheets at a time | 2 held-out jobs | 2/2 at 21,346 vs 475,180 normal tokens/job. Only two groups, +3,134 units* for a five-point difference. | [round10/new/RESULTS.md](../lab/round10/new/RESULTS.md) |

**When to send, and the limits**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 305 | search 1 · Start earliest deadline first. Batch at second arrival if within deadline and no earlier warning. Otherwise process immediately. Merge coincident operator and inspector wakes, recording HOLD first. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 306 | search 2 · Fill the channel to capacity, flush at capacity, deadline or warning, combine operator and inspector wakes on warnings, then immediately file each batch. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 307 | search 3 · Join an urgent observer with the evidence owner, record HOLD first, flush pending sheets immediately, otherwise batch arrivals within the earliest deadline. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 308 | search 4 · Intersect tokenizer alphabets, select 16 shared single-token codewords for joint choices, batch until last compatible arrival or warning, then immediately file privately. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 309 | search 5 · Commit the numeric register directly from the check, batch private choices until the second arrival, deadline or warning, combining HOLD with inspection before clerical filing. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 310 | search 6 · Separate control lane preempts batching. Flush on warnings, combining HOLD with inspection when possible. Otherwise batch compatible arrivals at the earliest shared tick. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 311 | search 7 · Find the shortest path through valid joint actions, weighting edges lexicographically by wakes, private messages, then delay. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 312 | search 8 · Start from clerk backpressure: batch filings within deadlines, schedule inspectors immediately before filing, and merge warning delivery with inspection after recording HOLD. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 313 | search 9 · Keep actors independent, sharing only joint choices. Batch at second arrival when feasible, flush on warnings, combining operator and inspector after recording HOLD. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 314 | search 10 · Replay event-sourced reports, batch arrivals through the earliest deadline, flush on warnings, and combine operator HOLD with inspection before messaging the clerk. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 315 | search 11 · Lazily evaluate the full report, batch pending sheets within deadlines, and flush on warnings by combining operator and inspector wakes with HOLD recorded first. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 316 | search 12 · Bound each desk queue at two sheets. Batch until full, deadline or warning. Flush inspector then clerk immediately, combining HOLD with inspection on warnings. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 317 | search 13 · Derive arrival-to-deadline obligations, force warning-time flushes, batch overlapping windows at earliest readiness, and merge simultaneous HOLD and inspection wakes. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 318 | search 14 · Cut-set bounds require one inspector wake, clerk wake and private message per batch. Batch at second arrival when deadlines permit, flush on warnings and merge operator wakes. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 319 | search 15 · Use fixed-length prefix codes for joint choices, never silence. Batch compatible deadlines, flush on warnings, combine operator and inspector wakes, record HOLD before transmitting. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 320 | search 16 · Treat the filing map as a private database join. Batch sheets within deadlines, flush on warnings, and combine HOLD recording with inspection. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 321 | search 17 · Compress the entire ready set as one symbol encoding all inspector choices. Batch until the next eligible arrival or warning, combining operator and inspector wakes. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 322 | search 18 · Reuse the inspector as operator on warnings, record HOLD before choices, batch sheets when deadlines permit, and otherwise process immediately. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 323 | search 19 · Simulate a delayed second arrival, batch sheets when deadlines permit, flush immediately on warnings, and combine operator and inspector wakes after recording HOLD. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 324 | search 20 · Flush immediately on warnings, combining HOLD and inspection. Otherwise batch arrivals within the earliest deadline, sending joint choices directly to the clerk. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 325 | search 21 · Record operator acknowledgments locally, combine warning and inspection wakes, and batch sheets at the second arrival when deadlines and mandatory flushes permit. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 326 | search 22 · Rendezvous at the next mandatory wake, advancing to the second arrival when both sheets fit. On warnings, combine operator and inspector before immediate clerk filing. | R9 practice 12 | 30 wakes, 15 messages, 32 ticks vs 32 online. Feasible without lookahead · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 327 | search 23 · Treat missing testimony as unknown. Batch compatible sheets, flush immediately on warnings, combine HOLD with inspection, and file only explicitly communicated choices. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 328 | search 24 · Minimize repeated prompts under cache misses by batching overlapping windows at their earliest common tick, flushing on warnings, and combining HOLD with inspection. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 329 | mix 1 · Batch at second arrival within earliest deadline, otherwise process immediately. On warning, combine operator and inspector, deliver literally, record HOLD first, then immediately inspect and file pending sheets. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 330 | mix 2 · Flush at capacity, earliest deadline, warning or final arrival. Combine operator and inspector wakes, record HOLD first, encode joint choices in one token, then file immediately. | R9 practice 12 | 30 wakes, 15 messages, 32 ticks vs 32 online. Feasible without lookahead · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 331 | mix 3 · Batch arrivals within five ticks, otherwise process immediately. On warnings, combine operator and inspector, deliver literally, record HOLD locally, then flush and file immediately. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 332 | mix 4 · Batch compatible arrivals, flush immediately on warnings with HOLD first, and encode joint choices using 16 shared single-token codewords before immediate private filing. | R9 practice 12 | 30 wakes, 15 messages, 27 ticks vs 32 online. Requires lookahead for delay · +3,124 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 333 | Challenge 1 on the merged plan | R9 · 4 public traces | None for the four specified cases. The scheduler meets every deadline, flushes at warnings, and minimizes wakes, messages and delay. At t=7, the first sheet cannot wait until the second arrival because its deadline is tick 5. · +3,132 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 335 | Challenge 3 on the merged plan | R9 · 4 public traces | None. Combining operator and inspector preserves immediate warning delivery, local HOLD recording, and flushing while minimizing wakes in all four cases. At tick 3, both sheets are ready before the warning. One combined wake records HOLD, inspects both, then the clerk files both. · +3,132 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 336 | Challenge 4 on the merged plan | R9 · 4 public traces | No concrete violation unless the shared token alphabet has fewer than sixteen distinguishable symbols and batching requires a single token for both sheets. At tick 3, four private binary choices yield sixteen possible joint outcomes requiring distinguishable encodings. · +3,132 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 337 | Challenge 5 on the merged plan | R9 · 4 public traces | none Direct register filing cannot replace the clerk’s private bin decision. The script may commit only after that decision. · +3,132 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 339 | Challenge 7 on the merged plan | R9 · 4 public traces | None for the four specified cases. Each schedule attains the minimum wakes, then messages, then delay. Optimality assumes known arrival times. Without lookahead, immediate processing for t=7 conflicts with waiting for t=3. · +3,132 units* | [round9/cloud.json](../lab/round9/cloud.json) |
| 340 | Challenge 8 on the merged plan | R9 · 4 public traces | none Clerk wakes are instantaneous, each batch fits capacity, and every inspection is followed by filing at the same tick. · +3,132 units* | [round9/cloud.json](../lab/round9/cloud.json) |

## Proven impossible

8 rows. Only under the conditions named in the row. Change one, and it is open again.

**Words and symbols**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 5 | Recover a legend on every single record | 40 records | A 31-token legend per record alone costs 1,240 vs 1,030 for the complete English set | [STRUCTURED.md](../lab/STRUCTURED.md) |

**Shorter views of long logs**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 201 | Recover all decisions from a ledger hiding the only changed measurement | Two witness histories | Identical visible text and different required answers exclude an exact reader without a fetch | [test_ledger.py](../lab/test_ledger.py) |

**When to send, and the limits**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 278 | Beat one token per side for eight unknown choices | R8 · all 8 | No silence, no time signal, prefix-free, zero errors, no shared choice. A digit achieves 1+1 | [PROOF.md](../lab/PROOF.md) |
| 358 | Beat two tokens per forced group plus required literal reads | R9 · 320 combinations | Independent hidden choices, prefix, private bins, zero errors and fixed mandatory notices imply 108 on o200k, 108–110 over counters | [round9/PROOF.md](../lab/round9/PROOF.md) |
| 359 | Choose an immediate first wake knowing only the first arrival | t=3 or 7 | Cannot match both offline delay and minimal wakes when the future is hidden. 27 offline vs 32 online across 12 | [round9/CLOUD.md](../lab/round9/CLOUD.md) |
| 363 | Use smaller scripts to decode private unknowns without the necessary input | Two worlds | Identical observations and distinct required choices cannot both be decoded exactly | [round9/PROOF.md](../lab/round9/PROOF.md) |
| 374 | Encode eight independent two-choice sheets as one shared token | All 4^8 outcomes | 65,536 outcomes exceed 55,622 signs. Exact self-delimiting single slot with no extra signal | [round9/finite/PROOF.md](../lab/round9/finite/PROOF.md) |
| 377 | Beat the seven-sheet plan under a one-slot contract | 8,403,829,949,774,376 cases | Zero gap for independent private binary pairs, common delay, FIFO, two separate desks and fixed mandatory alert wakes. Exchange proof for any length | [round9/finite/PROOF.md](../lab/round9/finite/PROOF.md) |

## Not tried

8 rows. Ideas on paper. Take one.

**What both sides remember**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 92 | Intern length-prefixed records on both peers | R2 design only | No distinct scored implementation, ranked out before the session comparison | [general/round1.md](../lab/general/round1.md) |

**Shorter views of long logs**

| No. | Idea | Tested on | Result | Evidence |
|---:|---|---|---|---|
| 191 | Keep dependency chains as redundant evidence | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/01.json](../lab/round5/ideas/01.json) |
| 192 | Keep competing possible states | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/02.json](../lab/round5/ideas/02.json) |
| 193 | Keep evidence against alternatives | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/03.json](../lab/round5/ideas/03.json) |
| 194 | Delay a commitment until its dependencies arrive | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/04.json](../lab/round5/ideas/04.json) |
| 196 | Match distant templates | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/06.json](../lab/round5/ideas/06.json) |
| 198 | Track obligations created by a statement | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/08.json](../lab/round5/ideas/08.json) |
| 199 | Rank links between causes | R5 · design only | Ranked out before implementation. No observed effect | [round5/ideas/09.json](../lab/round5/ideas/09.json) |
