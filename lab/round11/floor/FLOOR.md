# How little could a message cost?

| Kind | Text lower¹ | Text guess² | Meaning lower¹ | Meaning guess² |
|---|---:|---:|---:|---:|
| work order | 2.23 | 61.49 | 2.11 | 46.19 |
| progress | 1.81 | 65.77 | 1.69 | 39.90 |
| finding | 2.23 | 49.38 | 2.11 | 41.53 |
| question | 2.66 | 62.00 | 2.53 | 45.81 |
| answer | 2.23 | 39.54 | 2.11 | 30.10 |
| failure report | 2.23 | 60.13 | 2.11 | 45.81 |
| plan | 3.08 | 47.77 | 2.95 | 37.61 |
| correction | 3.08 | 62.89 | 2.95 | 47.98 |
| disagreement | 2.23 | 49.41 | 2.11 | 48.44 |
| numeric data | 3.92 | 58.07 | 3.79 | 37.20 |
| code change | 2.23 | 52.87 | 2.11 | 50.58 |
| history summary | 4.76 | 109.28 | 4.64 | 67.97 |
| Mean | 2.73 | 59.88 | 2.60 | 44.93 |

All columns count sender plus receiver in fractional tokens using log₂ 55,622 = 15.76 bits per ordinary shared symbol. These are information lengths, before literal safety text, setup or service costs. No observation here is a universal floor.

¹ Conditional subproblem. Hold the meaning pattern and the receiver’s context fixed, and vary each marked digit independently over ten values. Every resulting number is required, including leading zeros. Each assignment has a distinct meaning and one independent wording bit toggles the neutral prefix ‘Update.’. For n digits this gives 10ⁿ outcomes and twice as many exact strings. On this uniform subsource prefix coding requires at least n log₂10 bits for meaning, one more for wording, per boundary. For a worst-case fixed-length code round up each side separately. The count is a lower bound only if all those alternatives must remain distinguishable. A message already determined by context can need zero.

² Blind gpt-6.3-astra low continuations, then a normalized next-byte guessing game. The model sees only the prior and message kind. At byte t the program uses that forecast, prior and the true prefix through t−1. Start at 1/257 including end. In each suffix context from length 0 to 8, replace p with (observations of the next byte + 2p)/(context count + 2). Sum negative log₂ probability, including end. This is a proper predictive code with no zero probabilities. It is not a hidden model log probability. Mean cross-entropy bounds entropy from above in expectation for the specified source. One empirical cross-entropy is an estimate, not a sample-wise bound. The meaning description is a canonical sufficient set of facts for this pilot. Neither string equality nor entropy alone proves correct action.

The resulting means in bits per side are 472.0 exact and 354.1 semantic. Without the model guesses they are 506.7 and 357.4. This pilot is deliberately small. Do not transfer its numerical bounds to unrelated open text.

[Inputs and measurements](../../RECORDS.md) · [Computation](../../r11_floor.py)
