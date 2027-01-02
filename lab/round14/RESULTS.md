# Same facts and job record, no forwarded draft

| Arm | Wrote | Read | Both | Right / 62 | Correct in ≤6 | Message credits | Whole tokens | Whole credits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ultra | 938 | 938 | 1876 | 59 | 0 | 1.1256 | 48,699 | 8.621 |

## R32b stopped on the provider response

The sole unchanged arm 5 submission returned “stream disconnected before completion: Request blocked.” The CLI logged automatic reconnections within that one invocation. The receipt gives no reason for the block. No further request followed. The original four errors remain unidentified. [Diagnostic receipt](../RECORDS.md) · Admission reading (not published)

## First ten in the preselected mix

No complete pair. The fifth writer returned no usable text receipt. No trial lines can be shown for this arm.

**champion** · writer PermissionError, reader unavailable. Excluded from paired scores.

**global** · writer PermissionError, reader unavailable. Excluded from paired scores.

**events** · writer PermissionError, reader unavailable. Excluded from paired scores.

**mix** · writer PermissionError, reader unavailable. Excluded from paired scores.

## All four counters, two endpoints combined

| Arm | o200k | cl100k | Qwen | DeepSeek | Max 4 | Max without cl100k | Record ×2¹ | Book, both¹ | With setup¹ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ultra | 1876 | 1884 | 1930 | 1968 | 1968 | 1968 | 742 | 1787 | 4405 |

¹ Setup columns use o200k and price the actual batch of three records together, with job boundaries. Book counts both copies for a packed arm, the writer-only instruction for ultra and the extra writer-only word palette for global and mix. The complete client already includes this setup. Never add setup a second time.

## True price weighting

| Arm | Uncached in | Cache hits | Output | Reasoning subset | Fresh input credits | Cached credits | Output credits | Book + record credits² | Elapsed sum s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ultra | 31723 | 14848 | 2128 | 0 | 6.3446 | 0.1485 | 2.1280 | 0.5058 | 54.8 |

² Message credits use the writer output price and a fresh read, reconstructed from the visible line counts. The same fresh-input convention prices the shared book and record. Actual whole-client credits use the two subscription receipts with cache hits separated. They include instructions, fact inputs, the independent English account and reasoning. Author and judge overhead is excluded. These are rate-card equivalents, not extra paid calls. [OpenAI standard Codex pricing](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).

## Short and safe

| Arm | Meaning alone | Notices verbatim | Correct incl. notices | ≤6 made | ≤6 right | ≤6 right all counters | Signs only ≤6 right | ≤10 right | Unparsed grades |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ultra | 59 | 8 | 59 | 0 | 0 | 0 | 0 | 5 | 0 |

## Jobs · both tokens / correct out of n

| Group | n | ultra |
|---|---:|---:|
| 0 | 2 | 50 / 2 |
| 1 | 10 | 304 / 10 |
| 2 | 50 | 1522 / 47 |

## Kinds · both tokens / correct out of n

| Group | n | ultra |
|---|---:|---:|
| work order | 5 | 142 / 5 |
| progress | 5 | 132 / 5 |
| finding | 6 | 152 / 6 |
| question | 5 | 106 / 3 |
| answer | 5 | 130 / 5 |
| failure report | 5 | 182 / 5 |
| plan | 6 | 200 / 6 |
| correction | 5 | 170 / 5 |
| disagreement | 5 | 120 / 5 |
| numeric data | 5 | 220 / 5 |
| code change | 5 | 142 / 5 |
| history summary | 5 | 180 / 4 |

## Boundaries and limits

For each completed arm, one session for the writer and one independent session for the reader, all gpt-6.3-astra low. One frozen queue. Same job records and same private fact notes for all five writer prompts. No program expansion or hidden transfer to the reader. Full raw output forwarded unchanged. A line means one update. The desks process a transcript, so later lines are visible in the batch despite the instruction to use only earlier lines. This does not isolate live sequential behavior. The two short conversations and one 50-turn talk are small, correlated samples. No population-wide quality claim.

The private fact notebooks were written directly for this one wave before the word screen. They are invented test data, not supplied prose or an independent author panel. The reader received no keys. New warnings, approvals, bans and uncertainties were required as full sentences and priced twice. A missing verbatim notice fails even if the interpretation seems sound. The independent Astra judge saw the shared record, the correct facts and anonymized accounts, never the signal or the method name. Equal readings within an item were graded together.

Six or fewer o200k tokens for the entire standalone line, with no line break, was fixed in advance. Totals include every separator. The signs-only column additionally excludes literal words and unregistered glyphs. A grade is Y for correct, F for missing facts, A for role or next action, Q for number or code, T for time or condition, W for a weakened protection and I for invention. A question mark as a grade denotes unresolved coverage.

[Manifest](manifest.json) · [Facts actually used](inputs.json) · [Outcomes](messages.json) · [Per-side price and usage data](score.json) · Meter (not published)

## Limits of this wave

Four writers returned PermissionError. The client collapses a flagged request and an unexpected non-text event into that category. The saved records cannot distinguish causes. No substitute runs. Missing cells are unmeasured. No estimate for the extra cost of those calls or for the gap of any packed arm to half of ultra.

Offline word audit. 1,126 price rows across 193 English forms, with 283 spellings offered. The five apparent o200k gains in the initial screen disappeared when we kept code spans in place. All 899 eligible site tests on intact facts and all 747 on the ultra transcript tied on o200k. This only measures single-site substitutions. Whole phrases and joint changes can behave differently. [Corrected CSV header and frozen prices](priced.csv) · [Audit with code intact](intact.json) · [Ultra sites](ultra-sites.json)

Illustration only. Replacing two full recurrences of the Breeze pass with a declared event letter in the ultra transcript changes 1,876 tokens to 1,842, a 34-token reduction before the rule cost. The added event rule costs 130 across both desks relative to the names book. There is no comprehension result for this rewrite or for the [ten hand-written examples](illustration.json). Neither contributes to the trial.

The frozen source has a display header bug caused by importing a name-instruction string as the counter labels. Running r32_checkprice.py after the original screen repairs the two CSV headers by checking every row against the JSON arrays. The screen used priced.json. The earlier prices.json is diagnostic only. No changes to the frozen programs, keys or prompts. Run python -B audit14.py for a receipt check.
