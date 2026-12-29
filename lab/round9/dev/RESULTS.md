| 12 jobs | **All tokens/job** | **Credits/job** | Tokens/handover | Wakes/job | Right | Facts lost | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 151,077.7 | 0.8273 | 70.271 | 6.42 | 12/12 | 0 | 77.6 |
| Be brief | 149,813.7 | 0.7223 | 64.271 | 6.42 | 11/12 | 12 | 61.3 |
| Caveman ultra | 162,437.3 | 1.0282 | 53.062 | 6.42 | 10/12 | 16 | 68.1 |
| WJNscript 9 | 63,082.8 | 0.3467 | 1.396 | 2.92 | 12/12 | 0 | 33.2 |
| Without 1 · wake to verify | 113,434.4 | 0.6387 | 28.396 | 4.92 | 6/12 | 15 | 43.9 |
| Without 2 · separate | 101,889.8 | 0.6436 | 1.771 | 4.42 | 12/12 | 0 | 42.5 |
| Without 3 · manual reports | 97,546.4 | 0.7805 | 74.146 | 4.08 | 3/12 | 76 | 60.0 |

Job 11 has interrupted billing for brief and WJNscript. Those two billing averages use the eleven complete jobs each. All twelve grades, message counts and wakes stand. No gate is evaluated here. Partial client totals below omit one unreported turn in each affected arm.

Each job has four required handovers before automation, two mechanical and two private. Per-handover figures divide by 48, even when a script does the work. Wakes count every model request, including a resumed thread. Time is the sum of CLI round trips per job, including waits. Calls across jobs overlapped. Local file processing and simulated scheduling ticks are outside this clock.

## Total receipts

| Method | Input | Cached within input | Output | Client total | Estimated credits | Wakes | New threads | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 1,810,308 | 1,710,393 | 2,624 | 1,812,932 | 9.92773 | 77 | 41 | 931.7 |
| Be brief | 1,787,102 | 1,701,281 | 2,516 | 1,789,618 | 9.17325 | 77 | 41 | 735.8 |
| Caveman ultra | 1,947,097 | 1,801,131 | 2,151 | 1,949,248 | 12.33888 | 77 | 41 | 817.3 |
| WJNscript 9 | 785,741 | 741,776 | 263 | 786,004 | 4.11844 | 35 | 29 | 397.9 |
| Without 1 · wake to verify | 1,360,555 | 1,274,260 | 658 | 1,361,213 | 7.66490 | 59 | 41 | 526.6 |
| Without 2 · separate | 1,222,390 | 1,125,643 | 287 | 1,222,677 | 7.72321 | 53 | 29 | 510.4 |
| Without 3 · manual reports | 1,168,180 | 1,044,991 | 2,377 | 1,170,557 | 9.36618 | 49 | 32 | 720.2 |

Client tokens include the full model input and output, including cached context and reasoning. Credits are estimates at 50 per million new input tokens, 2.5 per million cached and 250 per million output. No cache writes were reported. Cache hits can change the ordering. See the [rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).

## New message content

| Method | Written | Read | Actual deliveries | Both per delivery | Style or book | Visible exchange | Questions | Refused | Bin errors | Failed holds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 1668 | 1705 | 53 | 63.642 | 0 | 34,829 | 0 | 0 | 0 | 0 |
| Be brief | 1524 | 1561 | 53 | 58.208 | 123 | 34,654 | 0 | 0 | 3 | 0 |
| Caveman ultra | 1255 | 1292 | 53 | 48.057 | 73,267 | 107,277 | 0 | 0 | 4 | 0 |
| WJNscript 9 | 15 | 52 | 20 | 3.350 | 4,968 | 9,269 | 0 | 0 | 0 | 0 |
| Without 1 · wake to verify | 15 | 1348 | 44 | 30.977 | 4,968 | 12,101 | 0 | 0 | 2 | 0 |
| Without 2 · separate | 24 | 61 | 29 | 2.931 | 2,304 | 8,018 | 0 | 0 | 0 | 0 |
| Without 3 · manual reports | 1818 | 1741 | 25 | 142.360 | 2,920 | 34,706 | 0 | 10 | 36 | 0 |

An actual delivery is a nonempty incoming message, including operator notices. Written attempts include refused content. This denominator is descriptive because different arms remove different work. Visible exchange sums newly supplied instructions, prompts and responses. It excludes client framing and prior context replays. A question means a transmitted question mark. No answer retries or optional downloads were made.

## Model-facing tokens on four counters

| Counter | Normal | Brief | Ultra | WJNscript | Share of ultra | Exact zero-error floor | Measured/floor |
|---|---:|---:|---:|---:|---:|---:|---:|
| o200k_base | 3373 | 3085 | 2547 | 67 | 2.63% | 67 | 1.0000 |
| cl100k_base | 3346 | 3060 | 2524 | 68 | 2.69% | 68 | 1.0000 |
| Qwen | 3602 | 3302 | 2756 | 68 | 2.47% | 68 | 1.0000 |
| deepseek-ai | 3341 | 3053 | 2509 | 67 | 2.67% | 67 | 1.0000 |

15 required decision windows plus 37 literal operator tokens give 67 o200k tokens, or 1.3958 per original handover. A through P each cost one token everywhere. The digits 123 together cost 1, 1, 3 and 1. The exhaustive check covered 192 job and choice combinations. The floor applies to correct, self-delimiting decisions in the [specified channel](../PROOF.md). Equal length does not imply correct decisions.

## Setup and break-even

| Method | One initial prefix | Pair | Handovers to cover the two books relative to this method |
|---|---:|---:|---:|
| Normal | 0 | 0 | 8 |
| Be brief | 3 | 6 | 8 |
| Caveman ultra | 1787 | 3574 | No premium |

WJNscript has 244 tokens for two sheets and 96 for one. Break-even assumes two peers retain a two-sheet book, compared with the same two peers retaining their alternative style once. It uses the observed average saving per original handover. The actual roles, repeated starts and cached prompts are all charged above.

## Failure ledger

| Job | Method | Wrong register fields | Missing or wrong selections | Wrong bins | Missed holds | Refused |
|---|---|---:|---:|---:|---:|---:|
| [03-brief](../../RECORDS.md) | Be brief | 8 | 4 | 3 | 0 | 0 |
| [06-ultra](../../RECORDS.md) | Caveman ultra | 8 | 4 | 4 | 0 | 0 |
| [07-ultra](../../RECORDS.md) | Caveman ultra | 4 | 0 | 0 | 0 | 0 |
| [01-wake](../../RECORDS.md) | Without 1 · wake to verify | 4 | 0 | 0 | 0 | 0 |
| [05-wake](../../RECORDS.md) | Without 1 · wake to verify | 0 | 0 | 2 | 0 | 0 |
| [06-wake](../../RECORDS.md) | Without 1 · wake to verify | 2 | 0 | 0 | 0 | 0 |
| [09-wake](../../RECORDS.md) | Without 1 · wake to verify | 3 | 0 | 0 | 0 | 0 |
| [10-wake](../../RECORDS.md) | Without 1 · wake to verify | 3 | 0 | 0 | 0 | 0 |
| [11-wake](../../RECORDS.md) | Without 1 · wake to verify | 3 | 0 | 0 | 0 | 0 |
| [02-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [03-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [04-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [05-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [06-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [07-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [08-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |
| [11-manual](../../RECORDS.md) | Without 3 · manual reports | 8 | 4 | 4 | 0 | 2 |
| [12-manual](../../RECORDS.md) | Without 3 · manual reports | 4 | 4 | 4 | 0 | 1 |

Facts lost are mismatches in eight mechanical and four private fields per job. An unreadable group loses its fields, even if an operator could repair the formatting. Misfiling and missed holds fail the job separately.

[Method](../METHOD.md) · [Job data](../../RECORDS.md) · [Model replies](../../RECORDS.md) · [All counts](counts.json) · [Per-job CSV](jobs.csv) · [Plain explanation](../PLAIN.md)
