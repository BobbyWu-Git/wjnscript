# How much can we omit without losing decisions?

**Missed the target.** Each reader must lose at most two correct answers out of 200, spend at most 20% of the full exchange on each counter and reduce the CLI total. The two sets of five jobs below are descriptive breakdowns. The decision uses all ten.

| Histories | Reader | Right, full → audit | Exchange, full → audit¹ | Kept | CLI kept | Credits² |
|---|---|---:|---:|---:|---:|---:|
| All ten | Sol | 195 → 194 | 418,884 → 60,607 | 14.47% | 51.75% | 23.21 → 6.03 |
| All ten | Astra | 198 → 193 | 417,956 → 58,794 | 14.07% | 42.71% | 113.02 → 40.96 |
| Less repetitive | Sol | 97 → 97 | 183,409 → 32,110 | 17.51% | 56.93% | 9.98 → 3.14 |
| Less repetitive | Astra | 100 → 97 | 182,955 → 31,016 | 16.95% | 47.14% | 51.48 → 20.57 |
| More repetitive | Sol | 98 → 97 | 235,475 → 28,497 | 12.10% | 47.35% | 13.23 → 2.89 |
| More repetitive | Astra | 98 → 96 | 235,001 → 27,778 | 11.82% | 38.96% | 61.54 → 20.38 |

¹ o200k_base includes instructions, view or full history, questions, every reply, lookup request text, supporting evidence and follow-up prompt. The question-specific retrieval uses one extra call per affected history, with only the flagged questions answered again. Other answers cannot change. The CLI also reports its own context. Each group has 100 questions per reader.

² Credit estimates use reported cache hits. See the [Codex rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business). Per million fresh input, cached input and output tokens respectively we applied 50, 2.5 and 250 for Sol and 200, 10 and 1,000 for Astra. Cache hits are counted once. Benchmark writing and grading are outside each arm. These are estimates for the reader calls only.

## Decisions

| Reader | Version | Actions | Joins | Paraphrases | Absent | First move | Blank |
|---|---|---:|---:|---:|---:|---:|---:|
| Sol | full | 48 | 50 | 49 | 48 | 9 | 0 |
| Sol | audit | 48 | 49 | 49 | 48 | 9 | 0 |
| Astra | full | 48 | 50 | 50 | 50 | 8 | 0 |
| Astra | audit | 47 | 49 | 48 | 49 | 7 | 0 |

Fifty questions of each kind. Ten first moves. Answers use question IDs, so an omitted answer has no effect on any later score.

- Sol got 194 right in both versions, lost 1, gained 0 and missed 5 in both.
- Astra got 193 right in both versions, lost 5, gained 0 and missed 2 in both.

## All requests

| Reader | Counter | Full | Audit | Kept |
|---|---|---:|---:|---:|
| Sol | o200k_base | 418,884 | 60,607 | 14.47% |
| Sol | cl100k_base | 418,769 | 60,761 | 14.51% |
| Sol | Qwen | 550,146 | 72,401 | 13.16% |
| Sol | deepseek-ai | 427,546 | 62,346 | 14.58% |
| Astra | o200k_base | 417,956 | 58,794 | 14.07% |
| Astra | cl100k_base | 417,848 | 58,937 | 14.10% |
| Astra | Qwen | 549,126 | 70,271 | 12.80% |
| Astra | deepseek-ai | 426,621 | 60,467 | 14.17% |

| Reader | Version | Fresh | Cached | Output | Total CLI | Follow-up questions / calls | Follow-up exchange¹ | Median s | Local prep s, all jobs |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sol | full | 430,708 | 211,968 | 4,564 | 647,240 | 0 / 0 | 0 | 17.60 | 0.10 |
| Sol | audit | 86,988 | 243,712 | 4,269 | 334,969 | 2 / 2 | 1,236 | 16.07 | 2.52 |
| Astra | full | 542,888 | 80,384 | 3,636 | 626,908 | 0 / 0 | 0 | 14.05 | 0.04 |
| Astra | audit | 184,018 | 80,384 | 3,350 | 267,752 | 0 / 0 | 0 | 14.23 | 2.12 |

Times include local preparation and each reader's CLI round trips, including any internal retries. Jobs overlapped. The full and short versions used separate fresh calls.

## How repetitive were the histories?

| Job | Template bytes | Added tokens¹ | Repeated 12-word windows | Text alone¹ | Inserted rows missing | Sol /20 | Astra /20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| lantern | 36.22% | 55.70% | 0.0% | 37,838 → 6,477 | 0/29 | 20 → 20 | 20 → 20 |
| grain | 38.83% | 55.05% | 0.0% | 36,166 → 5,550 | 0/22 | 20 → 20 | 20 → 20 |
| paper | 42.47% | 55.05% | 0.0% | 36,304 → 5,938 | 0/19 | 19 → 19 | 20 → 19 |
| morse | 41.09% | 55.02% | 0.0% | 33,693 → 4,550 | 0/14 | 18 → 18 | 20 → 18 |
| ferry | 40.14% | 55.51% | 0.1% | 35,569 → 5,046 | 0/18 | 20 → 20 | 20 → 20 |
| ink | 93.15% | 95.66% | 0.0% | 49,577 → 2,510 | 0/19 | 20 → 20 | 19 → 19 |
| cello | 94.55% | 95.62% | 0.0% | 38,421 → 1,977 | 0/14 | 20 → 19 | 20 → 20 |
| stairs | 92.01% | 95.37% | 0.0% | 43,255 → 7,281 | 0/20 | 18 → 18 | 19 → 18 |
| canopy | 93.04% | 95.10% | 0.0% | 47,671 → 9,926 | 0/25 | 20 → 20 | 20 → 20 |
| skates | 93.85% | 95.66% | 0.0% | 52,748 → 2,641 | 0/18 | 20 → 20 | 20 → 19 |

The first five jobs have at most 60% routine material by source bytes and incremental o200k tokens. Added tokens measure the difference with the template rows removed. Repeated windows count case-folded twelve-word sequences after their first occurrence. Serial numbers make that a much lower estimate. The texts alone total 411,242 → 51,896.

The audit probed 204,801 occurrences. It identified 176,583 hidden occurrences and named 176,583 through typed range summaries. The replay verified all 944 flagged source lines with multiplicity. The audit reports omissions. It cannot reconstruct each value from a range. The original files remain readable.

## Inspect the changes

| Job | Sol lost | Sol gained | Astra lost | Astra gained |
|---|---|---|---|---|
| lantern |  |  |  |  |
| grain |  |  |  |  |
| paper |  |  | 1 |  |
| morse |  |  | 3, 19 |  |
| ferry |  |  |  |  |
| ink |  |  |  |  |
| cello | 4 |  |  |  |
| stairs |  |  | 20 |  |
| canopy |  |  |  |  |
| skates |  |  | 7 |  |

## Study design

See the [precommitment](FREEZE.md), [previous loss audit](LOSSES.md), [case generator](../r6_cases.py) and [reader protocol](../r6_read.py). Sol wrote ten fictional histories and their keys without access to the program. Additional independent writing calls supplied four substantial documents per lower-repetition job. These documents are background reading. The writers of the core tasks did not see them, so the quiz does not directly test recall of those documents. This makes the subset easier to filter than a history where any paragraph can matter.

The filter sees the questions without the keys. Two readers answer all 20 questions per job, alternating which version comes first. Only an explicit request for omitted evidence triggers a lookup. A separate Astra call grades the deduplicated responses in shuffled order without labels, with the key and rationale. A single model grade per question has uncertainty. These synthetic examples cannot establish a universal savings rate.

From the project root run `python replay_round6.py` offline or use `--count` with the [counter dependencies](../BENCHMARK.md). Both versions verify input digests, reconstruct all ten jobs and check archive recovery, the numbered responses and totals. [Recorded usage and answers](answers) · [All results](result.json).
