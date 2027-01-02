# What the four signs actually saved

| Kind | n | Normal | Ultra | WJNscript | Right N / U / W | Client tokens N / U / W |
|---|---:|---:|---:|---:|---|---|
| work order | 8 | 373 | 309 | 209 | 8 / 8 / 8 | shared |
| progress | 8 | 338 | 280 | 176 | 8 / 8 / 8 | shared |
| finding | 8 | 344 | 274 | 188 | 8 / 8 / 8 | shared |
| question | 8 | 301 | 241 | 160 | 8 / 8 / 8 | shared |
| answer | 8 | 369 | 301 | 191 | 7 / 7 / 8 | shared |
| failure report | 8 | 361 | 307 | 200 | 8 / 5 / 8 | shared |
| plan | 8 | 383 | 327 | 215 | 8 / 8 / 8 | shared |
| correction | 8 | 377 | 329 | 206 | 8 / 8 / 8 | shared |
| disagreement | 8 | 361 | 303 | 180 | 8 / 8 / 8 | shared |
| numeric data | 8 | 397 | 359 | 205 | 8 / 8 / 8 | shared |
| code change | 8 | 385 | 347 | 196 | 8 / 8 / 8 | shared |
| history summary | 8 | 390 | 340 | 220 | 8 / 8 / 8 | shared |
| All | 96 | 4,379 | 3,717 | 2,346 | 95 / 92 / 96 | 93,374 / 96,180 / 91,317 |

On 96 unseen ordinary messages, 2,346 tokens passed the two agent boundaries vs 3,717 for ultra and 4,379 for normal. N / U / W gives normal, ultra and WJNscript. Counts are sums. Full-client usage is shared by all kinds on two batches, 46 turns across seven talks, then a 50-turn conversation. No missing calls in this final measurement.

**The gain comes from avoiding a rewrite.** The source is already a complete private draft. The sending model selects one opening sign or unchanged for each line. A program transports all the remaining words, charging them at the receiving model. Twenty lines had words replaced, eight disagreements, six edits and six findings. All 96 English receipts matched exactly. The other 76 lines used unchanged. Twenty-eight messages carried full notices.

Forwarding the original without another model writer would cost 2,332 reader tokens. Prefix packing lowered this to 2,308, saving 24. Selecting the marks took 38 tokens. **The method costs 14 more tokens than plain forwarding.** The forwarding comparison counts text only. It has no separate model score. If drafting the original from scratch cost as much as one literal copy, adding that initial emission would bring the winner to 4,678. This is a sensitivity calculation.

## Ten ordinary messages

The book defines four signs for “Can you”, “I disagree with”, “I changed” and “I found”. Only the last three paid in this set. The one-character selection depends on the original record. The next column shows everything read. These are the first ten substitutions with exact readbacks.

| Talk.turn | Sender | What reached the reader | Exact English readback |
|---|---|---|---|
| 2.2 | `反` | 反leaving a whole bar open. I’d keep the groove going through the first two beats of bar four. | I disagree with leaving a whole bar open. I’d keep the groove going through the first two beats of bar four. |
| 2.5 | `改` | 改the player’s loop end setting to `loopEnd = barStart + 4 * beatDuration` for the fourth bar. | I changed the player’s loop end setting to `loopEnd = barStart + 4 * beatDuration` for the fourth bar. |
| 2.10 | `记` | 记that the kick landed on time whenever I kept my left foot tapping through the fill. We need a beginner’s trial before we recommend that technique. | I found that the kick landed on time whenever I kept my left foot tapping through the fill. We need a beginner’s trial before we recommend that technique. |
| 3.4 | `改` | 改the board calculator to use `boards = ceil(players / 2)` separately for each division. | I changed the board calculator to use `boards = ceil(players / 2)` separately for each division. |
| 3.5 | `反` | 反rounding up for odd fields. I’d round down and give the spare player a bye. | I disagree with rounding up for odd fields. I’d round down and give the spare player a bye. |
| 4.1 | `记` | 记three proofs of the orchard woodcut in the flat drawer beside the mounting bench. | I found three proofs of the orchard woodcut in the flat drawer beside the mounting bench. |
| 4.5 | `改` | 改the layout script to use `gap_mm = 60` between sheets in the orchard group. | I changed the layout script to use `gap_mm = 60` between sheets in the orchard group. |
| 4.6 | `反` | 反giving every sheet the same gap. I prefer a wider break before the finished woodcut. | I disagree with giving every sheet the same gap. I prefer a wider break before the finished woodcut. |
| 4.10 | `记` | 记a faint pencil mark on the back of the pale trunk proof that looks like a Roman numeral. I’m unsure whether it indicates the printing order. | I found a faint pencil mark on the back of the pale trunk proof that looks like a Roman numeral. I’m unsure whether it indicates the printing order. |
| 7.7 | `改` | 改the crop preset to `padding_mm = 6` so your next export includes extra space on every side. The preset may also affect full-page exports. | I changed the crop preset to `padding_mm = 6` so your next export includes extra space on every side. The preset may also affect full-page exports. |

## Cost and quality

| Arm | Writer | Reader | o200k | cl100k | Qwen | DeepSeek | Worst four | Worst three | Right | Exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 2037 | 2342 | 4379 | 4389 | 4461 | 4461 | 4461 | 4461 | 95 | 74 |
| ultra | 1706 | 2011 | 3717 | 3723 | 3795 | 3797 | 3797 | 3797 | 92 | 23 |
| winner | 38 | 2308 | 2346 | 2352 | 2388 | 2398 | 2398 | 2398 | 96 | 96 |

| Arm | Requests | Input | Cached subset | Output | Reasoning subset | Total | Est. credits | Seconds summed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|normal|4|88,979|42,880|4,395|0|93,374|14.044|112.2|
|ultra|4|92,198|29,696|3,982|0|96,180|16.779|111.2|
|winner|4|88,837|29,696|2,480|90|91,317|14.605|84.0|

The worst relative ratio to ultra is 63.17% across all counters and 63.16% excluding cl100k. On o200k the traffic is 36.88% lower than ultra. The full client consumed 2.20% fewer tokens than normal, 5.06% fewer than ultra. Estimated credits are 4.00% higher than normal with fewer cached tokens. These are the same subscription model, low effort. No paid credits. Times are summed and do not estimate wall time with concurrency.

Each desk received a 39-token book. Its once-per-desk cost of 78 pays back at six messages vs ultra payload at this mix. The full client totals include all actual repetitions of instructions. There is no break-even vs simply forwarding the drafts with this extra selector. The six final arms cost 560,072 client tokens in total. Eight synthetic authors used another 174,376 and eleven blind judging calls 243,034. Development and meter refreshes are outside those totals.

The normal and ultra judges rejected the same interpretation of “answers that one” as “explains the jump”. It is plausible in context. Three other ultra responses left causation implicit. Keep the original scores without claiming a reliable quality gain from small differences. The winner returned 96 exact texts, including every notice.

## Why this is one unseen check

The final book was frozen before all eight independent authors were asked for data. This was an ordinary confirmation. No development winner had complete 96-message matched coverage at the required gain, so the sealed set stayed closed. No retrospective admission. This does not solve first-time composition in a general compressed language.

[Six-arm table](TABLE.md) · [Decision before authors](decision.json) · [Frozen book](../../RECORDS.md) · [Delivery counts](comparison.json) · [Reading records](../../RECORDS.md) · [Protocol](../PROTOCOL.md)

From the private project root run python -B audit12.py and python -B r30_replay.py --conversation 2 --turn 2. Both use saved records only.
