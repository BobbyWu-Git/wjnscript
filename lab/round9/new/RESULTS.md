| 20 jobs | **All tokens/job** | **Credits/job** | Tokens/handover | Wakes/job | Right | Facts lost | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 150,709.6 | 0.8343 | 65.350 | 6.40 | 19/20 | 10 | 61.7 |
| Be brief | 150,669.7 | 0.7306 | 60.750 | 6.40 | 17/20 | 30 | 76.4 |
| Caveman ultra | 162,032.9 | 0.9884 | 54.700 | 6.40 | 15/20 | 60 | 62.0 |
| WJNscript 9 | 64,762.2 | 0.3580 | 1.350 | 2.80 | 15/20 | 0 | 26.3 |
| Without 1 · wake to verify | 110,783.6 | 0.5735 | 28.350 | 4.80 | 15/20 | 4 | 51.5 |
| Without 2 · separate | 101,602.7 | 0.5184 | 1.750 | 4.40 | 20/20 | 0 | 46.9 |
| Without 3 · manual reports | 109,527.9 | 0.6950 | 70.925 | 4.60 | 12/20 | 36 | 56.0 |

WJNscript used **42.97%** of normal client tokens and **42.91%** of estimated normal credits. Its new message traffic was **2.47%** of ultra. Correct jobs numbered **15 versus 19**.

The four gates were client tokens ≤50%, estimated credits ≤50%, handover tokens ≤10% of ultra and accuracy at least normal. Missed gates include correct.

Each job has four required handovers before automation, two mechanical and two private. Per-handover figures divide by 80, even when a script does the work. Wakes count every model request, including a resumed thread. Time is the sum of CLI round trips per job, including waits. Calls across jobs overlapped. Local file processing and simulated scheduling ticks are outside this clock.

## Total receipts

| Method | Input | Cached within input | Output | Client total | Estimated credits | Wakes | New threads | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 3,010,220 | 2,838,292 | 3,972 | 3,014,192 | 16.68513 | 128 | 68 | 1233.0 |
| Be brief | 3,009,542 | 2,880,602 | 3,852 | 3,013,394 | 14.61150 | 128 | 68 | 1527.9 |
| Caveman ultra | 3,236,628 | 3,012,024 | 4,030 | 3,240,658 | 19.76776 | 128 | 68 | 1240.3 |
| WJNscript 9 | 1,294,881 | 1,214,202 | 363 | 1,295,244 | 7.16020 | 56 | 48 | 525.4 |
| Without 1 · wake to verify | 2,214,809 | 2,094,464 | 863 | 2,215,672 | 11.46916 | 96 | 68 | 1029.7 |
| Without 2 · separate | 2,031,598 | 1,922,633 | 456 | 2,032,054 | 10.36883 | 88 | 48 | 937.1 |
| Without 3 · manual reports | 2,186,877 | 2,028,724 | 3,681 | 2,190,558 | 13.89971 | 92 | 65 | 1119.8 |

Client tokens include the full model input and output, including cached context and reasoning. Credits are estimates at 50 per million new input tokens, 2.5 per million cached and 250 per million output. No cache writes were reported. Cache hits can change the ordering. See the [rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).

## New message content

| Method | Written | Read | Actual deliveries | Both per delivery | Style or book | Visible exchange | Questions | Refused | Bin errors | Failed holds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 2584 | 2644 | 87 | 60.092 | 0 | 57,369 | 0 | 0 | 2 | 0 |
| Be brief | 2400 | 2460 | 83 | 58.554 | 204 | 57,162 | 0 | 0 | 9 | 0 |
| Caveman ultra | 2158 | 2218 | 86 | 50.884 | 121,516 | 177,996 | 0 | 0 | 20 | 0 |
| WJNscript 9 | 24 | 84 | 32 | 3.375 | 8,576 | 15,576 | 0 | 0 | 11 | 0 |
| Without 1 · wake to verify | 24 | 2244 | 72 | 31.500 | 8,576 | 20,298 | 0 | 0 | 13 | 0 |
| Without 2 · separate | 40 | 100 | 48 | 2.917 | 3,840 | 13,351 | 0 | 0 | 0 | 0 |
| Without 3 · manual reports | 2805 | 2869 | 52 | 109.115 | 7,992 | 62,019 | 0 | 4 | 24 | 0 |

An actual delivery is a nonempty incoming message, including operator notices. Written attempts include refused content. This denominator is descriptive because different arms remove different work. Visible exchange sums newly supplied instructions, prompts and responses. It excludes client framing and prior context replays. A question means a transmitted question mark. No answer retries or optional downloads were made.

## Model-facing tokens on four counters

| Counter | Normal | Brief | Ultra | WJNscript | Share of ultra | Exact zero-error floor | Measured/floor |
|---|---:|---:|---:|---:|---:|---:|---:|
| o200k_base | 5228 | 4860 | 4376 | 108 | 2.47% | 108 | 1.0000 |
| cl100k_base | 5192 | 4806 | 4314 | 110 | 2.55% | 110 | 1.0000 |
| Qwen | 5628 | 5234 | 4744 | 110 | 2.32% | 110 | 1.0000 |
| deepseek-ai | 5168 | 4800 | 4316 | 108 | 2.50% | 108 | 1.0000 |

24 required decision windows plus 60 literal operator tokens give 108 o200k tokens, or 1.3500 per original handover. A through P each cost one token everywhere. The digits 123 together cost 1, 1, 3 and 1. The exhaustive check covered 320 job and choice combinations. The floor applies to correct, self-delimiting decisions in the [specified channel](../PROOF.md). Equal length does not imply correct decisions.

## Setup and break-even

| Method | One initial prefix | Pair | Handovers to cover the two books relative to this method |
|---|---:|---:|---:|
| Normal | 0 | 0 | 8 |
| Be brief | 3 | 6 | 9 |
| Caveman ultra | 1787 | 3574 | No premium |

WJNscript has 244 tokens for two sheets and 96 for one. Break-even assumes two peers retain a two-sheet book, compared with the same two peers retaining their alternative style once. It uses the observed average saving per original handover. The actual roles, repeated starts and cached prompts are all charged above.

## Failure ledger

| Job | Method | Wrong register fields | Missing or wrong selections | Wrong bins | Missed holds | Refused |
|---|---|---:|---:|---:|---:|---:|
| [05-normal](../../RECORDS.md) | Normal | 8 | 2 | 2 | 0 | 0 |
| [05-brief](../../RECORDS.md) | Be brief | 4 | 2 | 2 | 0 | 0 |
| [09-brief](../../RECORDS.md) | Be brief | 8 | 4 | 4 | 0 | 0 |
| [17-brief](../../RECORDS.md) | Be brief | 8 | 4 | 3 | 0 | 0 |
| [01-ultra](../../RECORDS.md) | Caveman ultra | 8 | 4 | 4 | 0 | 0 |
| [05-ultra](../../RECORDS.md) | Caveman ultra | 8 | 4 | 4 | 0 | 0 |
| [08-ultra](../../RECORDS.md) | Caveman ultra | 8 | 4 | 4 | 0 | 0 |
| [11-ultra](../../RECORDS.md) | Caveman ultra | 8 | 4 | 4 | 0 | 0 |
| [15-ultra](../../RECORDS.md) | Caveman ultra | 8 | 4 | 4 | 0 | 0 |
| [06-bundle](../../RECORDS.md) | WJNscript 9 | 0 | 0 | 1 | 0 | 0 |
| [13-bundle](../../RECORDS.md) | WJNscript 9 | 0 | 0 | 4 | 0 | 0 |
| [14-bundle](../../RECORDS.md) | WJNscript 9 | 0 | 0 | 1 | 0 | 0 |
| [16-bundle](../../RECORDS.md) | WJNscript 9 | 0 | 0 | 1 | 0 | 0 |
| [20-bundle](../../RECORDS.md) | WJNscript 9 | 0 | 0 | 4 | 0 | 0 |
| [05-wake](../../RECORDS.md) | Without 1 · wake to verify | 0 | 0 | 1 | 0 | 0 |
| [10-wake](../../RECORDS.md) | Without 1 · wake to verify | 0 | 0 | 4 | 0 | 0 |
| [13-wake](../../RECORDS.md) | Without 1 · wake to verify | 0 | 0 | 4 | 0 | 0 |
| [17-wake](../../RECORDS.md) | Without 1 · wake to verify | 4 | 0 | 0 | 0 | 0 |
| [20-wake](../../RECORDS.md) | Without 1 · wake to verify | 0 | 0 | 4 | 0 | 0 |
| [01-manual](../../RECORDS.md) | Without 3 · manual reports | 8 | 4 | 4 | 0 | 2 |
| [05-manual](../../RECORDS.md) | Without 3 · manual reports | 8 | 4 | 4 | 0 | 1 |
| [13-manual](../../RECORDS.md) | Without 3 · manual reports | 0 | 0 | 1 | 0 | 0 |
| [14-manual](../../RECORDS.md) | Without 3 · manual reports | 0 | 0 | 2 | 0 | 0 |
| [15-manual](../../RECORDS.md) | Without 3 · manual reports | 8 | 4 | 4 | 0 | 1 |
| [16-manual](../../RECORDS.md) | Without 3 · manual reports | 0 | 0 | 1 | 0 | 0 |
| [18-manual](../../RECORDS.md) | Without 3 · manual reports | 0 | 0 | 4 | 0 | 0 |
| [20-manual](../../RECORDS.md) | Without 3 · manual reports | 0 | 0 | 4 | 0 | 0 |

Facts lost are mismatches in eight mechanical and four private fields per job. An unreadable group loses its fields, even if an operator could repair the formatting. Misfiling and missed holds fail the job separately.

[Method](../METHOD.md) · [Job data](../../RECORDS.md) · [Model replies](../../RECORDS.md) · [All counts](counts.json) · [Per-job CSV](jobs.csv) · [Plain explanation](../PLAIN.md)
