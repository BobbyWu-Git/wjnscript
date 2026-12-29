| Astra low | All tokens/job | Credits/job | Tokens/handover | Requests/job | Correct | Lost facts | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 63,840.5 | 6.1858 | 22.200 | 3.00 | 10/10 | 0 | 43.8 |
| Round 10 | 42,985.9 | 3.4526 | 14.000 | 2.00 | 10/10 | 0 | 27.5 |

Round 10 kept **67.33%** of normal client tokens and **55.81%** of estimated credits. Correct jobs were **10 vs 10**.

The ten code reviews have one decision handover per job and one literal operator notice read in both arms. Both arms keep the original hold. The final repairs passed 60/60 behavior checks vs 60/60. The intermediate version changes one function and is expected to retain the second defect.

No ultra arm was specified for this workflow. Missed at least one half-bill condition. The brief targets closed choices, with two candidate patches for each of two findings. This does not measure open-ended code generation.

## Client receipts

| Arm | All tokens | Input | Cached input | Output | Credits | Requests | Starts | Sum seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 638,405 | 638,209 | 347,264 | 196 | 61.85764 | 30 | 30 | 438.5 |
| Round 10 | 429,859 | 429,749 | 271,232 | 110 | 34.52572 | 20 | 20 | 275.3 |

All client input and output are included. Cached input is a subset of input, reasoning is in output. Subtract the preceding cumulative receipt once per continuation. Approximate credits use 200 per million uncached input, 10 per million cached and 1,000 per million output under the [Astra rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business). Time sums per-call elapsed seconds and includes service waits. Jobs overlapped. Admission waits and offline script execution are outside the timer.

## New message content

| Arm | Written | Read | Style or book | Visible exchange | o200k | cl100k | Qwen | DeepSeek |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 46 | 176 | 0 | 12,665 | 222 | 236 | 236 | 234 |
| Round 10 | 10 | 130 | 960 | 12,699 | 140 | 140 | 140 | 140 |

The written column includes any refused attempts. Each receiver input counts once when first supplied. The visible exchange also includes role prompts, style, evidence, local output and generated text. Repeated context and system setup are charged to the client bill. Lost facts count wrong choices. A wrong action or missing hold separately fails the job.

## Errors by job

| Job | Arm | Missing or wrong facts | Action errors | Missed holds |
|---|---|---:|---:|---:|
| None | | | | |

[Cases](../../RECORDS.md) · [Replies](../../RECORDS.md) · [All measurements](counts.json) · [Per-job CSV](jobs.csv) · [Limits](../PLAIN.md)
