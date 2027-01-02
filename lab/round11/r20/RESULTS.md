# A shared sign language with no preferred script

| Generation | Writer | Reader | Both | Right | Invalid sends | Worst of four | Worst without cl100k | Both books | Whole client | Seconds | Credit equivalent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [0](../../RECORDS.md) | 252 | 285 | 537 | 40/40 | 0 | 589 | 589 | 1176 | 45,380 | 77.7 | 1.851 |
| [1](../../RECORDS.md) | 199 | 231 | 430 | 38/40 | 2 | 484 | 484 | 1176 | 45,270 | 32.7 | 7.133 |
| [2](../../RECORDS.md) | 200 | 232 | 432 | 40/40 | 0 | 484 | 484 | 1176 | 45,295 | 33.6 | 7.157 |
| [3](../../RECORDS.md) | 199 | 231 | 430 | 39/40 | 1 | 482 | 482 | 1176 | 45,304 | 33.6 | 7.167 |

On the 40 composed practice messages, generation 2 used 432 tokens, 70.67% under ultra’s 1,473 and one token more than the best 3,000-sign R17 pair. Both books together cost 1,176 vs 60,290. This means 46 messages to cover the book against ultra payload alone if it is read just once. With the full ultra instruction on its side, setup is already cheaper. Actual client tokens 45,295 vs 45,580 normal. Credit equivalents 7.157 vs normal 5.242, so there is no blanket bill saving. Cache hits vary. The two open messages escaped in full. The 38 controlled packets were read directly. This does not qualify for the open sealed suite.

Each position has its own alphabet. There are 10 subject, 20 predicate, 20 evidence and 20 follow-up entries, plus the decimal part. English is the reference rendering. It gives no priority to the signs. An item can be a mnemonic from a longer proposed term, an operator, or a freely assigned glyph. Arabic, Thai and Hebrew fragments are read in logical Unicode order. Visual order can differ across terminals.

Each generation priced all 24 ordered arrangements of two signs, a number, then two more signs. Generation 0 started with one-character cues from the proposals. Generation 1 made two greedy passes over every eligible scalar for each observed meaning, charging actual neighboring glyphs. It failed turns 20 and 27, substituting a Thai glyph for an Arabic one and inserting a space. Both sender failures survived into the listener outcome. Generation 2 retired each suspect at its original position and optimized without cl100k. The parallel control applied the same feedback with all four makers. This is a coordinate search, not a joint optimality proof. Only directly tested symbols on observed packets are known to have been read.

The fixed-feedback four-maker search projected [432, 452, 484, 444] versus [432, 458, 484, 444] without cl100k. Identical books share the same evidence when applicable. No claim of a language-family advantage follows from a difference in inventory size.

## Ten actual signals from the first multilingual pair

The sign origins name the proposal language, not a claim that a single character translates a phrase. Order is continuation, predicate, quantity, subject, evidence.

| Signal | Reader in full | Source of the five parts, in logical order |
|---|---|---|
| `ตأ3g+` | The login bug is fixed. All 3 tests passed. I need your review before I proceed. | `ต` Thai · `أ` Arabic · 3 decimal · `g` Indonesian · `+` operator |
| `แج5样×` | The glaze sample has been replaced. I reproduced it 5 times. I will prepare a replacement today. | `แ` Thai · `ج` Persian · 5 decimal · `样` Mandarin Chinese · `×` operator |
| `รw22v−` | The irrigation plan has been revised. 22 tests failed. I will compare the two versions next. | `ร` Thai · `w` Swahili · 22 decimal · `v` Hungarian · `−` operator |
| `ομ7ה*` | The lighting cue is still unchanged. We need 7 more samples. Please record the result before moving on. | `ο` Greek · `μ` Greek · 7 decimal · `ה` Hebrew · `*` operator |
| `دا14ב#` | The train timetable is now complete. The affected batch is 14. I will document the cause after verification. | `د` Arabic · `ا` Arabic · 14 decimal · `ב` Hebrew · `#` operator |
| `كำ10音−` | The audio mix is back on schedule. 10 tests failed. Can you reproduce this on your side? | `ك` Arabic · `ำ` Thai · 10 decimal · `音` Mandarin Chinese · `−` operator |
| `pق22ד^` | The lens mount is ready for comparison. I restored 22 entries. Please tell me who should handle the next step. | `p` Quechua · `ق` Arabic · 22 decimal · `ד` Hebrew · `^` operator |
| `ıμ3g%` | The login bug is still unchanged. We rejected 3 percent of the batch. Please keep the original for comparison. | `ı` Turkish · `μ` Greek · 3 decimal · `g` Indonesian · `%` operator |
| `ıυ22样/` | The glaze sample failed inspection. I split it into 22 parts. Please keep the original for comparison. | `ı` Turkish · `υ` Greek · 22 decimal · `样` Mandarin Chinese · `/` operator |
| `รυ24v/` | The irrigation plan failed inspection. I split it into 24 parts. I will compare the two versions next. | `ร` Thai · `υ` Greek · 24 decimal · `v` Hungarian · `/` operator |

## Ten after cost search and repair

Order is continuation, predicate, quantity, evidence, subject. A generic assignment identifies script or punctuation only.

| Signal | Reader in full | Source of the five parts, in logical order |
|---|---|---|
| `ود3+s` | The login bug is fixed. All 3 tests passed. I need your review before I proceed. | `و` Arabic · `د` Persian · 3 decimal · `+` operator · `s` Finnish |
| `رج5'"` | The glaze sample has been replaced. I reproduced it 5 times. I will prepare a replacement today. | `ر` Persian · `ج` Persian · 5 decimal · `'` Symbols assigned · `"` Symbols assigned |
| `cw22(v` | The irrigation plan has been revised. 22 tests failed. I will compare the two versions next. | `c` French · `w` Swahili · 22 decimal · `(` Symbols assigned · `v` Hungarian |
| `ير7de` | The lighting cue is still unchanged. We need 7 more samples. Please record the result before moving on. | `ي` Arabic · `ر` Arabic · 7 decimal · `d` French · `e` Finnish |
| `دا14#,` | The train timetable is now complete. The affected batch is 14. I will document the cause after verification. | `د` Arabic · `ا` Arabic · 14 decimal · `#` operator · `,` Symbols assigned |
| `คร10((` | The audio mix is back on schedule. 10 tests failed. Can you reproduce this on your side? | `ค` Thai · `ร` Thai assigned · 10 decimal · `(` Symbols assigned · `(` Symbols assigned |
| `iل22,#` | The lens mount is ready for comparison. I restored 22 entries. Please tell me who should handle the next step. | `i` Quechua · `ل` Arabic · 22 decimal · `,` Symbols assigned · `#` Symbols assigned |
| `صر3%s` | The login bug is still unchanged. We rejected 3 percent of the batch. Please keep the original for comparison. | `ص` Arabic · `ر` Arabic · 3 decimal · `%` operator · `s` Finnish |
| `صح22/"` | The glaze sample failed inspection. I split it into 22 parts. Please keep the original for comparison. | `ص` Arabic · `ح` Arabic · 22 decimal · `/` operator · `"` Symbols assigned |
| `cح24/v` | The irrigation plan failed inspection. I split it into 24 parts. I will compare the two versions next. | `c` French · `ح` Arabic · 24 decimal · `/` operator · `v` Hungarian |

## Search population

Seven groups of four languages were commissioned. One group had no usable response. No retry. The six complete groups produced 1,965 proposals for 82 meanings, 21 to 24 per meaning. Proposals and endings are model suggestions, not translations certified by a native speaker. Distinct sources below include language families with extensive suffix and word composition. The sign selector can use a single glyph from a longer expression. The table also prices the entire suggestion in its packet.

Arabic, Bengali, Finnish, French, Georgian, Greek, Hebrew, Hindi, Hungarian, Indonesian, Inuktitut, Italian, Japanese, Korean, Mandarin Chinese, Persian, Portuguese, Quechua, Spanish, Swahili, Thai, Turkish, Vietnamese, Zulu.

The full shared file has 55,622 ordinary single-token forms, 22,206 visible without edge whitespace. Removing cl100k and testing the pinned tokenizers increased the pool to 64,703 and 28,747 respectively. All 64,703 strings were inserted into each of five slot environments and the counts shared across meanings occupying the same position. The corresponding receipts store histograms, best per-script candidates and a digest for replay. This is separate from actual adjacent-pair optimization, which requires individual safe nonnumeric signs. Its eligible inventories are 1,216 and 3,875. Coverage does not imply that every symbol is visually safe or understood by a model.

| Script | o200k | cl100k | Qwen | DeepSeek | Shared | Shared without cl100k |
|---|---:|---:|---:|---:|---:|---:|
| Latin | 134727 | 89823 | 94595 | 71744 | 51465 | 52012 |
| Han | 7396 | 839 | 25432 | 35185 | 737 | 4451 |
| Kana | 628 | 150 | 1389 | 679 | 133 | 358 |
| Korean | 2360 | 281 | 3567 | 1120 | 267 | 887 |
| Cyrillic | 14209 | 729 | 4142 | 5251 | 512 | 2108 |
| Arabic | 7964 | 97 | 3903 | 3133 | 97 | 1294 |
| Greek | 1506 | 44 | 232 | 635 | 44 | 80 |
| Symbols | 6115 | 5854 | 8257 | 3531 | 2107 | 2196 |

Unlike an isolated decoded-vocabulary listing, these inventories use ordinary encode checks. Six extra round-trippable forms were present in the older byte-level enumeration. Their union is included to avoid losing an eligible candidate. This accounts for small differences from the supplied script census.

[Every suggested sign, isolated and in context](../../RECORDS.md) · [Full search](../../RECORDS.md) · [Astra source proposals](../../RECORDS.md) · [Chosen assignments](../../RECORDS.md) · [Read the short book](../../RECORDS.md) · [Grammar control](../r17/RESULTS.md)
