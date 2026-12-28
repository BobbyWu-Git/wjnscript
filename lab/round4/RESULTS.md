# Round 4 · independent notes-view comparison

The [frozen rules](FREEZE.md) apply to each reader separately. The comparison uses visible prompts, search requests, returned evidence, repeated context and answers. Model harness overhead is shown separately.

| Reader / input | Right /200 | Actions | Joins | Paraphrases | Missing facts | First action /10 | Lookup batches | Lookups | Misses | Median seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sol full | 194 | 46 | 49 | 49 | 50 | 9 | 0 | 0 | 0 | 12.827 |
| Sol notes | 191 | 43 | 49 | 49 | 50 | 7 | 10 | 81 | 6 | 17.936 |
| Astra full | 194 | 46 | 48 | 50 | 50 | 9 | 0 | 0 | 0 | 12.818 |
| Astra notes | 195 | 47 | 48 | 50 | 50 | 9 | 10 | 68 | 0 | 17.322 |

Each question category has 50 items. Time includes local preparation, answer generation and provider retries, excluding administrative usage checks. Requests ran concurrently. Medians are observed latency, not isolated inference speed.

| Reader | Tokenizer | Full | Notes | Share retained | One fifth or less |
|---|---|---:|---:|---:|---|
| Sol | o200k_base | 366,064 | 283,895 | 77.55% | no |
| Sol | cl100k_base | 368,479 | 286,288 | 77.69% | no |
| Sol | Qwen | 455,944 | 349,927 | 76.75% | no |
| Sol | deepseek-ai | 371,054 | 284,821 | 76.76% | no |
| Sol | CLI reported, incl. wrappers | 594,548 | 740,812 | 124.60% | separate |
| Astra | o200k_base | 365,160 | 278,987 | 76.40% | no |
| Astra | cl100k_base | 367,571 | 281,329 | 76.54% | no |
| Astra | Qwen | 454,935 | 344,084 | 75.63% | no |
| Astra | deepseek-ai | 370,132 | 279,732 | 75.58% | no |
| Astra | CLI reported, incl. wrappers | 574,122 | 696,988 | 121.40% | separate |

## By history

| Case | Full body | Without historical rows | Notes body | Sol full → notes | Astra full → notes |
|---|---:|---:|---:|---:|---:|
| [harvest](histories/01.txt) | 32,689 | 1,938 | 9,308 | 20 → 20 | 19 → 19 |
| [nightfall](histories/02.txt) | 34,466 | 1,526 | 20,013 | 20 → 20 | 20 → 20 |
| [joinery](histories/03.txt) | 36,235 | 1,351 | 11,124 | 19 → 19 | 18 → 18 |
| [ribbons](histories/04.txt) | 37,867 | 1,603 | 12,822 | 20 → 19 | 19 → 19 |
| [orchid](histories/05.txt) | 39,577 | 1,563 | 34,375 | 19 → 18 | 19 → 19 |
| [degree](histories/06.txt) | 31,802 | 1,700 | 18,213 | 19 → 17 | 19 → 20 |
| [backdrop](histories/07.txt) | 33,680 | 1,456 | 9,858 | 17 → 20 | 20 → 20 |
| [drift](histories/08.txt) | 35,301 | 1,286 | 864 | 20 → 19 | 20 → 20 |
| [gloss](histories/09.txt) | 37,153 | 1,273 | 1,017 | 20 → 19 | 20 → 20 |
| [loft](histories/10.txt) | 38,735 | 1,529 | 11,441 | 20 → 20 | 20 → 20 |

This last table uses o200k_base before instructions, questions, replies and fetches. The other token table is the pass test. The no-history size retains the command headers and everything about the open job.

## Reproducibility

Run `python replay_round4.py` from the project root. It reconstructs the source cases, checks the notes code and all prompt digests, checks all byte round trips and rebuilds the grade totals from the saved answers. Add `--count` with the benchmark dependencies to retokenize. No model calls occur during replay.

The isolated writer created twelve live artifacts and four templates per job. A seeded renderer expands only closed-case reports. Their row count is selected for length before viewing any compression. No generated command ran. Four kinds of questions are shuffled except for the first action. The notes arm can request a single batch of up to 18 literal or block lookups. Every response is capped at 3,600 characters per lookup. The second call, if used, includes the entire view and questions again.

Fresh Sol and Astra sessions read each version separately with alternating order. A separate Astra context judged the shuffled distinct responses against the key without arm or model labels. This is model grading. Wording and partial credit can affect individual judgments. Original writer responses remain intact. The joinery key was corrected before testing to 1,959 mm², the difference between 9,159 and 7,200.
