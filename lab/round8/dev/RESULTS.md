# Development race

| Method | Written | Read | Tokens per handover | Share of ultra | Jobs right |
|---|---:|---:|---:|---:|---:|
| Normal | 595 | 622 | 50.708 | 178.97% | 12/12 |
| Be brief | 300 | 327 | 26.125 | 92.21% | 12/12 |
| Caveman ultra | 327 | 353 | 28.333 | 100.00% | 12/12 |
| WJNscript 8 | 24 | 62 | 3.583 | 12.65% | 12/12 |
| Both forms local | 0 | 38 | 1.583 | 5.59% | 11/12 |
| Private prefix minimum | 24 | 62 | 3.583 | 12.65% | Theorem |
| Local minimum | 0 | 38 | 1.583 | 5.59% | Theorem |

o200k_base. Each of 12 jobs requires two decisions. Divide by 24 handover opportunities, excluding public intake and closure. The local arm delivers only 3 mandatory notices, averaging 12.67 tokens per actual notice. Its zero selection cost requires access to signed records and routing sheets at the two endpoints. It cannot replace a private assessment.

## Whole jobs

| Method | Deliveries | Model calls | Ask-backs | Style or codebook read | Full exchange | CLI total | Credits | Sum seconds¹ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 24 | 36 | 0 | 0 | 29,166 | 851,270 | 5.476 | 452.4 |
| Be brief | 24 | 36 | 0 | 108 | 28,684 | 850,722 | 7.273 | 487.7 |
| Caveman ultra | 24 | 36 | 0 | 64,332 | 92,962 | 915,189 | 7.370 | 367.6 |
| WJNscript 8 | 24 | 36 | 0 | 7,452 | 12,641 | 834,732 | 5.163 | 468.8 |
| Both forms local | 3 | 3 | 0 | 78 | 160 | 91,750 | 0.320 | 24.7 |

¹ Sum of model round trips, which overlapped and include rate-limit waits. Local processing is outside the timer. A model call is one fresh invocation. An ask-back is a transmitted question mark. There is no answer retry. CLI totals include startup, all inputs and all outputs. Credits are estimates at [standard Sol rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) of 50, 2.5 and 250 per million uncached input, cached input and output tokens. Receipt timing and cache effects vary.

## Payback if instructions persist

| Alternative | One copy | Two agents | First handover count paying for the extra book² |
|---|---:|---:|---:|
| Normal | 0 | 0 | 9 |
| Be brief | 3 | 6 | 19 |
| Caveman ultra | 1787 | 3574 | No premium |
| WJNscript 8 | 207 | 414 | No premium |

² Relative to WJNscript 8 at the observed mean difference per handover. This is token amortization, ignoring cache prices and assuming the two agents can each retain one copy. In the actual experiment the prefix was charged on every fresh turn. Fixed job instructions, role directions, private evidence, local actions and table reads enter the whole exchange. No setup charge is removed from the CLI column.

## Tokenizer and bound checks

| Counter | Normal | Brief | Ultra | Relay | Private minimum | Relay / minimum | Local | Local / ultra |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| o200k_base | 50.708 | 26.125 | 28.333 | 3.583 | 3.583 | 1.0000 | 1.583 | 5.59% |
| cl100k_base | 52.792 | 27.208 | 30.167 | 3.583 | 3.583 | 1.0000 | 1.583 | 5.25% |
| Qwen | 54.542 | 27.208 | 30.167 | 3.583 | 3.583 | 1.0000 | 1.583 | 5.25% |
| deepseek-ai | 54.542 | 28.208 | 31.750 | 3.583 | 3.583 | 1.0000 | 1.583 | 4.99% |

## Isolated mechanisms

A deterministic replay of the same correct records. Plain transmits one status sentence group per step and one English selection per field. Every other row switches just the named feature unless explicitly combined. The count includes literal notices. Read and write counts refer to model-facing pieces, not to network packets. No model calls or reliability claims are added here.

| Change | Written | Read | Total | Saved vs plain |
|---|---:|---:|---:|---:|
| plain | 1,778 | 1,816 | 3,594 | 0 |
| collect | 434 | 1,816 | 2,250 | 1,344 |
| dispatch | 1,778 | 472 | 2,250 | 1,344 |
| book | 1,416 | 1,454 | 2,870 | 724 |
| state | 1,250 | 1,288 | 2,538 | 1,056 |
| guess | 1,586 | 1,624 | 3,210 | 384 |
| batch | 1,706 | 1,744 | 3,450 | 144 |
| both_scripts | 434 | 472 | 906 | 2,688 |
| prefix | 24 | 62 | 86 | 3,508 |
| framed | 23 | 61 | 84 | 3,510 |

Collect lets the script originate status. Dispatch consumes it locally. Book gives each field a digit. State transmits changed status fields only. Guess uses a free end marker for a correct first-choice forecast. Batch joins three findings. Both scripts combines collection and dispatch. Prefix combines all but free-end guessing. Framed adds it back at the bundle level. Empty frames here are a counterfactual available only with a reliable, free end marker. The live parser refuses missing codes.

[Full token and outcome data](result.json) · [Local-path data](local.json) · [Per-job CSV](jobs.csv) · [Logged turns](runs) · [Protocol](../METHOD.md) · [Proof](../../PROOF.md)
