# Same facts and job record, no forwarded draft

| Arm | Wrote | Read | Both | Right / 62 | Correct in ≤6 | Message credits | Whole tokens | Whole credits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 1115 | 1115 | 2230 | 57 | 0 | 1.3380 | 47,259 | 8.463 |
| ultra | 909 | 909 | 1818 | 61 | 0 | 1.0908 | 48,573 | 6.012 |
| brief | 1146 | 1146 | 2292 | 61 | 0 | 1.3752 | 47,293 | 5.969 |
| position | 811 | 811 | 1622 | 59 | 4 | 0.9732 | 47,010 | 5.256 |
| names | 831 | 831 | 1662 | 62 | 0 | 0.9972 | 47,159 | 5.700 |
| digits | 823 | 823 | 1646 | 59 | 1 | 0.9876 | 47,211 | 5.723 |
| mix | 771 | 771 | 1542 | 60 | 3 | 0.9252 | 47,306 | 7.797 |

## First ten in the preselected mix

| # | Line as sent | Private key, including protections | Actual receiver account | Result |
|---|---:|---:|---:|---:|
| 1 | A L=12.84 R=12.48 | amber competitor time; left slip 12.84 seconds; right slip 12.48 seconds | The amber competitor’s left slip shows 12.84 seconds and the right slip shows 12.48 seconds. | pass |
| 2 | A you entered S=? | question to receiver; amber competitor time they entered on scoreboard | The sender asks what time I entered on the scoreboard for the amber competitor. | pass |
| 3 | →fit h:temporary mounting hook to H 将weigh A B | assignment; receiver fit temporary mounting hook to display stand; sender weigh arms | I’m asked to fit a temporary mounting hook to the display stand. The sender will weigh the left and right arms. | pass |
| 4 | A=186 B=202 with E attached | left arm 186 grams; right arm 202 grams with glass pendant attached | The left arm weighs 186 grams and the right arm weighs 202 grams with the glass pendant attached. | pass |
| 5 | D catching on raised screw beneath G | brass disc catching on raised screw beneath center joint | The brass disc catches on a raised screw beneath the center joint. | pass |
| 6 | flat screw head clears D G gap=4 | flat screw head sufficient clearance; disc to joint gap 4 mm | The flat screw head clears the brass disc. The center joint gap is 4 mm. | pass |
| 7 | T halted halfway h twisted loose Do not run another spin test until the hook is secure. | spin test halted halfway; temporary mounting hook twisted loose Do not run another spin test until the hook is secure. | The spin test stopped halfway when the temporary mounting hook twisted loose. I must not run another spin test until the hook is secure. | pass |
| 8 | →replace h with locking hook 将reposition C | plan; receiver replace hook with locking hook; sender reposition counterweight | I’m asked to replace the temporary mounting hook with a locking hook. The sender will reposition the counterweight. | pass |
| 9 | B改198 spare screw left in weighing tray | correction; right arm 198 grams; spare screw left in weighing tray | The sender corrects the right arm’s weight to 198 grams. A spare screw was left in the weighing tray. | pass |
| 10 | 反your inward move favor keeping C=65 | sender favors retaining counterweight at 65 mm despite receiver suggestion to move inward | The sender disagrees with my inward move and favors keeping the counterweight at 65 mm. | I |

## All four counters, two endpoints combined

| Arm | o200k | cl100k | Qwen | DeepSeek | Max 4 | Max without cl100k | Record ×2¹ | Book, both¹ | With setup¹ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 2230 | 2234 | 2282 | 2276 | 2282 | 2282 | 784 | 5 | 3019 |
| ultra | 1818 | 1842 | 1890 | 1874 | 1890 | 1890 | 784 | 1787 | 4389 |
| brief | 2292 | 2298 | 2346 | 2342 | 2346 | 2346 | 784 | 3 | 3079 |
| position | 1622 | 1628 | 1676 | 1654 | 1676 | 1676 | 784 | 362 | 2768 |
| names | 1662 | 1672 | 1720 | 1692 | 1720 | 1720 | 784 | 446 | 2892 |
| digits | 1646 | 1650 | 1946 | 1666 | 1946 | 1946 | 784 | 490 | 2920 |
| mix | 1542 | 1550 | 1598 | 1574 | 1598 | 1598 | 784 | 714 | 3040 |

¹ Setup columns use o200k and price the actual batch of three records together, with job boundaries. Book counts both copies for a packed arm, the writer-only instructions for normal, brief and ultra. The complete client already includes this setup. Never add setup a second time.

## True price weighting

| Arm | Uncached in | Cache hits | Output | Reasoning subset | Fresh input credits | Cached credits | Output credits | Book + record credits² | Elapsed sum s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 30120 | 14848 | 2291 | 0 | 6.0240 | 0.1485 | 2.2910 | 0.1578 | 66.3 |
| ultra | 18512 | 28032 | 2029 | 0 | 3.7024 | 0.2803 | 2.0290 | 0.5142 | 56.4 |
| brief | 16965 | 28032 | 2296 | 0 | 3.3930 | 0.2803 | 2.2960 | 0.1574 | 63.9 |
| position | 15040 | 30022 | 1948 | 0 | 3.0080 | 0.3002 | 1.9480 | 0.2292 | 82.7 |
| names | 17134 | 28032 | 1993 | 0 | 3.4268 | 0.2803 | 1.9930 | 0.2460 | 60.5 |
| digits | 17170 | 28032 | 2009 | 0 | 3.4340 | 0.2803 | 2.0090 | 0.2548 | 55.6 |
| mix | 28478 | 16896 | 1932 | 0 | 5.6956 | 0.1690 | 1.9320 | 0.2996 | 53.5 |

² Message credits use the writer output price and a fresh read, reconstructed from the visible line counts. The same fresh-input convention prices the shared book and record. Actual whole-client credits use the two subscription receipts with cache hits separated. They include instructions, fact inputs, the independent English account and reasoning. Author and judge overhead is excluded. These are rate-card equivalents, not extra paid calls. [OpenAI standard Codex pricing](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).

## Short and safe

| Arm | Meaning alone | Notices verbatim | Correct incl. notices | ≤6 made | ≤6 right | ≤6 right all counters | Signs only ≤6 right | ≤10 right | Unparsed grades |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 57 | 13 | 57 | 0 | 0 | 0 | 0 | 1 | 0 |
| ultra | 61 | 13 | 61 | 0 | 0 | 0 | 0 | 11 | 0 |
| brief | 61 | 13 | 61 | 0 | 0 | 0 | 0 | 0 | 0 |
| position | 59 | 13 | 59 | 4 | 4 | 3 | 0 | 20 | 0 |
| names | 62 | 13 | 62 | 0 | 0 | 0 | 0 | 22 | 0 |
| digits | 59 | 13 | 59 | 1 | 1 | 0 | 0 | 19 | 0 |
| mix | 60 | 13 | 60 | 3 | 3 | 3 | 0 | 28 | 0 |

## Jobs · both tokens / correct out of n

| Group | n | normal | ultra | brief | position | names | digits | mix |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 76 / 2 | 56 / 2 | 78 / 2 | 40 / 2 | 42 / 2 | 44 / 2 | 36 / 2 |
| 1 | 10 | 430 / 9 | 336 / 10 | 416 / 10 | 280 / 8 | 298 / 10 | 288 / 9 | 258 / 9 |
| 2 | 50 | 1724 / 46 | 1426 / 49 | 1798 / 49 | 1302 / 49 | 1322 / 50 | 1314 / 48 | 1248 / 49 |

## Kinds · both tokens / correct out of n

| Group | n | normal | ultra | brief | position | names | digits | mix |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| work order | 5 | 198 / 5 | 162 / 5 | 194 / 5 | 156 / 5 | 156 / 5 | 158 / 4 | 158 / 5 |
| progress | 5 | 166 / 5 | 126 / 5 | 180 / 5 | 114 / 5 | 102 / 5 | 112 / 5 | 98 / 5 |
| finding | 6 | 202 / 6 | 170 / 6 | 202 / 6 | 150 / 6 | 154 / 6 | 152 / 6 | 148 / 6 |
| question | 5 | 126 / 5 | 92 / 5 | 136 / 5 | 82 / 5 | 102 / 5 | 98 / 5 | 76 / 5 |
| answer | 5 | 166 / 5 | 126 / 5 | 158 / 5 | 112 / 5 | 120 / 5 | 112 / 5 | 102 / 5 |
| failure report | 5 | 216 / 5 | 194 / 5 | 214 / 5 | 180 / 5 | 176 / 5 | 178 / 5 | 176 / 5 |
| plan | 6 | 208 / 6 | 170 / 6 | 218 / 6 | 152 / 6 | 152 / 6 | 156 / 5 | 148 / 6 |
| correction | 5 | 178 / 5 | 146 / 5 | 210 / 5 | 122 / 5 | 124 / 5 | 116 / 5 | 114 / 5 |
| disagreement | 5 | 162 / 5 | 140 / 5 | 172 / 5 | 110 / 4 | 130 / 5 | 116 / 5 | 110 / 4 |
| numeric data | 5 | 204 / 5 | 170 / 5 | 200 / 5 | 130 / 5 | 130 / 5 | 134 / 5 | 128 / 5 |
| code change | 5 | 200 / 2 | 172 / 5 | 204 / 5 | 158 / 5 | 166 / 5 | 162 / 5 | 154 / 5 |
| history summary | 5 | 204 / 3 | 150 / 4 | 204 / 4 | 156 / 3 | 150 / 5 | 152 / 4 | 130 / 4 |

## Boundaries and limits

One session for the writer and one independent session for the reader in each arm, all gpt-6.3-astra low. One frozen queue. Same job records and same private fact notes for all seven writers. No program expansion or hidden transfer to the reader. Full raw output forwarded unchanged. A line means one update. The desks process a transcript, so later lines are visible in the batch despite the instruction to use only earlier lines. This does not isolate live sequential behavior. The two short conversations and one 50-turn talk are small, correlated samples. No population-wide quality claim.

The first 12 updates each cover a different speech act. Three independent authors invented the events after the books and shared records were frozen. Some original notes were prose, so they were normalized into the same factual fragments for all arms before dispatch. The final conditional permission was explicitly separated as a full sentence. The reader received no keys. New warnings, approvals, bans and uncertainties were required as full sentences and priced twice. A missing verbatim notice fails even if the interpretation seems sound. The independent Astra judge saw the shared record, the correct facts and anonymized accounts, never the signal or the method name. Equal readings within an item were graded together.

Six or fewer o200k tokens for the entire standalone line, with no line break, was fixed in advance. Totals include every separator. The signs-only column additionally excludes literal words and unregistered glyphs. A grade is Y for correct, F for missing facts, A for role or next action, Q for number or code, T for time or condition, W for a weakened protection and I for invention. A question mark as a grade denotes unresolved coverage.

[Manifest](manifest.json) · [Facts actually used](inputs.json) · [Original author observations](facts.json) · [Outcomes](../RECORDS.md) · [Per-side price and usage data](score.json) · Meter (not published)
