# Frozen confirmation

| Method | Written | Read | Tokens per handover | Share of ultra | Jobs right |
|---|---:|---:|---:|---:|---:|
| Normal | 805 | 849 | 41.350 | 122.88% | 19/20 |
| Be brief | 611 | 655 | 31.650 | 94.06% | 19/20 |
| Caveman ultra | 651 | 695 | 33.650 | 100.00% | 19/20 |
| WJNscript 8 | 87 | 87 | 4.350 | 12.93% | 18/20 |
| Both forms local | 0 | 63 | 1.575 | 4.68% | 20/20 |
| Private prefix minimum | 40 | 103 | 3.575 | 10.62% | Theorem |
| Local minimum | 0 | 63 | 1.575 | 4.68% | Theorem |

o200k_base. Each of 20 jobs requires two decisions. Divide by 40 handover opportunities, excluding public intake and closure. The local arm delivers only 5 mandatory notices, averaging 12.60 tokens per actual notice. Its zero selection cost requires access to signed records and routing sheets at the two endpoints. It cannot replace a private assessment.

## Whole jobs

| Method | Deliveries | Model calls | Ask-backs | Style or codebook read | Full exchange | CLI total | Credits | Sum seconds¹ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 39 | 60 | 0 | 0 | 54,130 | 1,424,449 | 11.096 | 668.9 |
| Be brief | 40 | 60 | 0 | 180 | 53,912 | 1,424,099 | 7.831 | 720.9 |
| Caveman ultra | 40 | 60 | 0 | 107,220 | 161,032 | 1,531,164 | 15.113 | 718.7 |
| WJNscript 8 | 37 | 57 | 0 | 11,799 | 62,495 | 1,363,908 | 11.708 | 676.2 |
| Both forms local | 5 | 5 | 0 | 105 | 188 | 114,367 | 0.376 | 39.4 |

¹ Sum of model round trips, which overlapped and include rate-limit waits. Local processing is outside the timer. A model call is one fresh invocation. An ask-back is a transmitted question mark. There is no answer retry. CLI totals include startup, all inputs and all outputs. Credits are estimates at [standard Sol rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) of 50, 2.5 and 250 per million uncached input, cached input and output tokens. Receipt timing and cache effects vary.

## Payback if instructions persist

| Alternative | One copy | Two agents | First handover count paying for the extra book² |
|---|---:|---:|---:|
| Normal | 0 | 0 | 12 |
| Be brief | 3 | 6 | 15 |
| Caveman ultra | 1787 | 3574 | No premium |
| WJNscript 8 | 207 | 414 | No premium |

² Relative to WJNscript 8 at the observed mean difference per handover. This is token amortization, ignoring cache prices and assuming the two agents can each retain one copy. In the actual experiment the prefix was charged on every fresh turn. Fixed job instructions, role directions, private evidence, local actions and table reads enter the whole exchange. No setup charge is removed from the CLI column.

## Tokenizer and bound checks

| Counter | Normal | Brief | Ultra | Relay | Private minimum | Relay / minimum | Local | Local / ultra |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| o200k_base | 41.350 | 31.650 | 33.650 | 4.350 | 3.575 | 1.2168 | 1.575 | 4.68% |
| cl100k_base | 42.250 | 32.350 | 34.600 | 4.350 | 3.575 | 1.2168 | 1.575 | 4.55% |
| Qwen | 43.100 | 32.350 | 35.850 | 4.475 | 3.575 | 1.2517 | 1.575 | 4.39% |
| deepseek-ai | 44.750 | 34.600 | 36.850 | 4.375 | 3.575 | 1.2238 | 1.575 | 4.27% |

## Isolated mechanisms

A deterministic replay of the same correct records. Plain transmits one status sentence group per step and one English selection per field. Every other row switches just the named feature unless explicitly combined. The count includes literal notices. Read and write counts refer to model-facing pieces, not to network packets. No model calls or reliability claims are added here.

| Change | Written | Read | Total | Saved vs plain |
|---|---:|---:|---:|---:|
| plain | 2,965 | 3,028 | 5,993 | 0 |
| collect | 725 | 3,028 | 3,753 | 2,240 |
| dispatch | 2,965 | 788 | 3,753 | 2,240 |
| book | 2,360 | 2,423 | 4,783 | 1,210 |
| state | 2,083 | 2,146 | 4,229 | 1,764 |
| guess | 2,638 | 2,701 | 5,339 | 654 |
| batch | 2,845 | 2,908 | 5,753 | 240 |
| both_scripts | 725 | 788 | 1,513 | 4,480 |
| prefix | 40 | 103 | 143 | 5,850 |
| framed | 36 | 99 | 135 | 5,858 |

Collect lets the script originate status. Dispatch consumes it locally. Book gives each field a digit. State transmits changed status fields only. Guess uses a free end marker for a correct first-choice forecast. Batch joins three findings. Both scripts combines collection and dispatch. Prefix combines all but free-end guessing. Framed adds it back at the bundle level. Empty frames here are a counterfactual available only with a reliable, free end marker. The live parser refuses missing codes.

[Full token and outcome data](result.json) · [Local-path data](local.json) · [Per-job CSV](jobs.csv) · [Logged turns](runs) · [Protocol](../METHOD.md) · [Proof](../../PROOF.md)
