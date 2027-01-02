# Does a spoken ending pay?

The same 40 invented messages cover 24 combinations of person, time, polarity or question, and certainty. A fresh Astra-low pair wrote and read each arm. All include the complete literal certainty sentence, regardless of the shorter marker. It costs 182 reader tokens over forty turns. The literal also helps the reader infer one dimension. This is a control for grammar choices.

| Scheme | Sender | Reader | Both | Right | Wrong signals | Book per desk | Whole bill | Seconds | Credit equivalent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| position | 199 | 381 | 580 | 40/40 | 0 | 496 | 44,696 | 27.5 | 4.316 |
| sound | 352 | 534 | 886 | 40/40 | 0 | 227 | 44,464 | 33.7 | 6.896 |
| silent | 286 | 468 | 754 | 40/40 | 0 | 235 | 44,348 | 28.5 | 6.820 |
| syllable | 241 | 423 | 664 | 40/40 | 0 | 475 | 44,738 | 28.7 | 4.358 |

Position uses the 24 permutations of four components. With their identities known, the order can carry all 24 cases without another sign. The full written endings encode person, tense, mode, and certainty individually. The silent variant emits only differences from I, past, affirmative, confirmed. One kana syllable instead combines all four features. Native phonetic meaning was not required in the arbitrary syllable arm. All systems cut or add the same signs at both boundaries.

All four reached 40/40 and the sender made no signal error. Position won on raw traffic. Silent endings won on first-use cost including both books, 1,224 versus 1,572 for position. At this mix position repays the extra 522 tokens for two dictionaries at 120 messages. In a repeated-client setting the silent arm consumed 44,348 across the two full calls. Position consumed 44,696. The grammatical test has a built-in advantage over open instructions because it uses an exact controlled language. No extrapolation to general speech.

| Scheme | o200k | cl100k | Qwen | DeepSeek | Worst with cl100k | Worst without |
|---|---:|---:|---:|---:|---:|---:|
| position | 580 | 580 | 632 | 580 | 632 | 632 |
| sound | 886 | 928 | 938 | 928 | 938 | 938 |
| silent | 754 | 796 | 806 | 796 | 806 | 806 |
| syllable | 664 | 668 | 712 | 660 | 712 | 712 |

## Written ending origins

A proposal is a mnemonic supplied by the named language desk. Meanings here are assigned by the book, and no claim of linguistic equivalence follows. Tie order is deterministic.

| Function | Sign | Proposed from |
|---|---|---|
| I | 我 | Japanese |
| you | 你 | Mandarin Chinese |
| simple past | i | Finnish |
| future with will | 次 | Japanese |
| affirmative | だ | Japanese |
| negative without contractions | न | Hindi |
| question | e | Hungarian |
| confirmed | 确 | Mandarin Chinese |
| unverified | 혹 | Korean |

The earlier draft used 東. Replacing it with 东 before the model trials changed theoretical cl100k writer cost in the position arm from 208 to 199. All scores refer only to the latter.

[Reference](../../RECORDS.md) · [Position](../../RECORDS.md) · [All endings](../../RECORDS.md) · [Silent](../../RECORDS.md) · [One syllable](../../RECORDS.md)
