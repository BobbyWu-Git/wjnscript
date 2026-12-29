| Astra low | All tokens/job | Credits/job | Tokens/handover | Requests/job | Correct | Lost facts | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 199,831.1 | 10.1633 | 56.414 | 9.10 | 18/20 | 30 | 335.9 |
| Caveman ultra | 215,897.6 | 11.6856 | 38.224 | 9.10 | 19/20 | 12 | 487.6 |
| Frozen round 9 | 84,869.6 | 7.3808 | 1.138 | 4.00 | 20/20 | 0 | 181.9 |
| Round 10 | 38,010.2 | 4.4006 | 0.828 | 1.80 | 20/20 | 0 | 85.8 |

Round 10 kept **19.02%** of normal client tokens and **43.30%** of estimated credits. Correct jobs were **20 vs 18**.

Frozen round 9 used 42.47% of normal tokens, 72.62% of normal credits and 2.98% of ultra message traffic. Missed credits.

Round 10 used 19.02% of normal tokens, 43.30% of normal credits and 2.17% of ultra message traffic. Met all four thresholds on these jobs.

The denominator is 116 original handovers over 58 sheets. Each pass has a machine register handover and a review handover. Every literal operator read is charged. No extra denominator is granted for holds or packet splitting.

## Where the map was available

The new service files locally in sixteen jobs. On the other four it uses the frozen private clerk. Map availability is fixed by job before running the comparison. Jobs with more sheets are concentrated in the map-available subset. Compare methods on the same rows.

| Astra low | All tokens/job | Credits/job | Tokens/handover | Requests/job | Correct | Lost facts | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 214,659.2 | 10.5264 | 56.600 | 9.75 | 14/16 | 30 | 359.7 |
| Caveman ultra | 231,880.8 | 11.9245 | 38.660 | 9.75 | 16/16 | 0 | 550.8 |
| Frozen round 9 | 92,843.4 | 7.5506 | 1.080 | 4.38 | 16/16 | 0 | 190.9 |
| Round 10 | 34,272.3 | 3.8206 | 0.720 | 1.62 | 16/16 | 0 | 77.0 |

### Private clerk required

| Astra low | All tokens/job | Credits/job | Tokens/handover | Requests/job | Correct | Lost facts | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 140,518.5 | 8.7106 | 55.250 | 6.50 | 4/4 | 0 | 240.6 |
| Caveman ultra | 151,965.0 | 10.7301 | 35.500 | 6.50 | 3/4 | 12 | 234.5 |
| Frozen round 9 | 52,974.2 | 6.7017 | 1.500 | 2.50 | 4/4 | 0 | 146.0 |
| Round 10 | 52,961.8 | 6.7207 | 1.500 | 2.50 | 4/4 | 0 | 120.7 |

### Seven-sheet jobs only

| Astra low | All tokens/job | Credits/job | Tokens/handover | Requests/job | Correct | Lost facts | Seconds/job |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal | 475,180.0 | 15.3620 | 55.786 | 21.00 | 2/2 | 0 | 363.8 |
| Caveman ultra | 511,574.0 | 17.0661 | 34.286 | 21.00 | 2/2 | 0 | 937.5 |
| Frozen round 9 | 171,178.0 | 11.1560 | 0.571 | 8.00 | 2/2 | 0 | 559.2 |
| Round 10 | 21,346.0 | 3.5695 | 0.214 | 1.00 | 2/2 | 0 | 32.3 |

## Client receipts

| Arm | All tokens | Input | Cached input | Output | Credits | Requests | Starts | Sum seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 3,996,622 | 3,991,612 | 3,158,249 | 5,010 | 203.26509 | 182 | 68 | 6717.1 |
| Caveman ultra | 4,317,952 | 4,314,113 | 3,331,313 | 3,839 | 233.71213 | 182 | 68 | 9751.3 |
| Frozen round 9 | 1,697,391 | 1,696,523 | 1,013,456 | 868 | 147.61596 | 80 | 60 | 3639.0 |
| Round 10 | 760,204 | 759,932 | 338,134 | 272 | 88.01294 | 36 | 32 | 1715.2 |

All client input and output are included. Cached input is a subset of input, reasoning is in output. Subtract the preceding cumulative receipt once per continuation. Approximate credits use 200 per million uncached input, 10 per million cached and 1,000 per million output under the [Astra rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business). Time sums per-call elapsed seconds and includes service waits. Jobs overlapped. Admission waits and offline script execution are outside the timer.

## New message content

| Arm | Written | Read | Style or book | Visible exchange | o200k | cl100k | Qwen | DeepSeek |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 3242 | 3302 | 0 | 78,257 | 6544 | 6480 | 7066 | 6390 |
| Caveman ultra | 2187 | 2247 | 121,516 | 197,660 | 4434 | 4364 | 4904 | 4348 |
| Frozen round 9 | 36 | 96 | 9,728 | 19,874 | 132 | 134 | 134 | 132 |
| Round 10 | 32 | 64 | 3,200 | 8,641 | 96 | 100 | 100 | 98 |

The written column includes any refused attempts. Each receiver input counts once when first supplied. The visible exchange also includes role prompts, style, evidence, local output and generated text. Repeated context and system setup are charged to the client bill. Lost facts count wrong choices and missing or wrong register fields. A wrong action or missing hold separately fails the job.

## Errors by job

| Job | Arm | Missing or wrong facts | Action errors | Missed holds |
|---|---|---:|---:|---:|
| [12](../../RECORDS.md) | Normal | 18 | 6 | 0 |
| [14](../../RECORDS.md) | Normal | 12 | 4 | 0 |
| [7](../../RECORDS.md) | Caveman ultra | 12 | 4 | 0 |

[Cases](../../RECORDS.md) · [Replies](../../RECORDS.md) · [All measurements](counts.json) · [Per-job CSV](jobs.csv) · [Limits](../PLAIN.md)
