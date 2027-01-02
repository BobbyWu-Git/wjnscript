Incomplete. Pages [7, 8, 10] were withheld from all comparisons after unanswered or refused requests. The paired figures cover only 66/96 messages. 7/8 conversations have complete coverage. No whole-set conclusion is eligible. Partial receipts outside the paired set are retained separately.

| Kind | Normal | Best rival¹ | Ours | Conditional floor² | Gap | Right, ours / normal |
|---|---:|---:|---:|---:|---:|---:|
| work order | 98.00 | ultra 81.60 (4/5) | 90.80 | 1.10 | +89.70 | 5 / 3 of 5 |
| progress | 102.17 | ultra 84.83 (5/6) | 89.50 | 6.45 | +83.05 | 4 / 4 of 6 |
| finding | 97.00 | ultra 84.60 (3/5) | 89.40 | 4.60 | +84.80 | 3 / 3 of 5 |
| question | 86.00 | ultra 70.80 (5/5) | 77.20 | 9.50 | +67.70 | 4 / 5 of 5 |
| answer | 102.80 | ultra 88.80 (4/5) | 94.00 | 7.05 | +86.95 | 3 / 4 of 5 |
| failure report | 93.00 | ultra 81.00 (4/6) | 83.00 | 14.23 | +68.77 | 6 / 4 of 6 |
| plan | 95.67 | ultra 82.67 (4/6) | 90.33 | 5.69 | +84.65 | 5 / 4 of 6 |
| correction | 98.33 | ultra 81.33 (4/6) | 92.33 | 4.07 | +88.26 | 6 / 5 of 6 |
| disagreement | 93.00 | ultra 78.67 (6/6) | 86.33 | 9.30 | +77.03 | 5 / 5 of 6 |
| numeric data | 114.40 | ultra 104.40 (3/5) | 107.20 | 9.75 | +97.45 | 4 / 4 of 5 |
| code change | 105.14 | ultra 96.57 (4/7) | 101.14 | 3.88 | +97.26 | 5 / 5 of 7 |
| history summary | 113.50 | ultra 101.50 (2/4) | 108.50 | 1.16 | +107.34 | 3 / 4 of 4 |
| Overall | 99.61 | ultra 86.12 (48/66) | 92.18 | 6.52 | +85.66 | 53 / 50 of 66 |

¹ Shortest measured comparison arm for each category, even when it lost facts. Each cell counts new content on both model boundaries, o200k. The overall comparison selects one arm on the entire set. The elicited and PACT arms are prompt adaptations, not the authors’ systems.

² Fractional token equivalent for the mandatory literals and a hypothetical family in which every unprotected decimal digit can independently vary. This is conditional on those values being necessary and independent. It is not an estimate of the true distribution of these particular conversations. A negative gap would challenge the assumptions or signal losses. The gap is the observed cost minus this conditional number.

Largest gap: history summary (107.34 tokens). Ours used 107.04% of ultra traffic and 100.45% of the normal client tokens.

## What the desks spent

| Arm | Written | Read | Messages right | Conversations right | All client tokens | Credits | Requests | Reasoning | Seconds | Setup | Unparsed grades |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 3133 | 3441 | 50/66 | 2/7 | 391,421 | 57.254 | 18 | 0 | 289.6 | 0 | 8 |
| brief | 3079 | 3387 | 48/66 | 4/7 | 391,319 | 56.079 | 18 | 0 | 267.8 | 27 | 10 |
| ultra | 2688 | 2996 | 48/66 | 2/7 | 406,601 | 48.177 | 18 | 9 | 297.6 | 16083 | 10 |
| pact | 3089 | 3397 | 48/66 | 4/7 | 391,571 | 55.806 | 18 | 0 | 279.0 | 279 | 12 |
| elicited | 3034 | 3342 | 47/66 | 4/7 | 391,587 | 53.583 | 18 | 0 | 274.8 | 396 | 5 |
| wjn | 2888 | 3196 | 53/66 | 4/7 | 393,197 | 50.991 | 18 | 0 | 274.0 | 2268 | 9 |

Credits are rate-card estimates using the observed cached/uncached split and all outputs. One request is one wake. Seconds sum overlapping round trips and include rate waits. Keys, judges and predictors are experimental overhead excluded equally. All legible actions written by the receiving model enter client output. Roles start afresh on each page.

## Counter check

| Arm | o200k | cl100k | Qwen | DeepSeek | Semantic passes | Numbers at delivery | Rejected pages |
|---|---:|---:|---:|---:|---:|---:|---:|
| normal | 6574 | 6629 | 6890 | 6738 | 51 | 66 | 0 |
| brief | 6466 | 6541 | 6802 | 6634 | 49 | 66 | 0 |
| ultra | 5684 | 5731 | 5992 | 5838 | 50 | 66 | 0 |
| pact | 6486 | 6511 | 6774 | 6648 | 48 | 66 | 0 |
| elicited | 6376 | 6421 | 6684 | 6526 | 47 | 66 | 0 |
| wjn | 6084 | 6121 | 6388 | 6230 | 53 | 66 | 0 |

## Extra transport screens

Identical normal sender, different service wrappers. These are token screens only, with no added inference or claims of correct action. A binary store can compress bytes, but after expansion a normal reader still consumes every original text token.

- plain o200k_base 6574, cl100k_base 6629, Qwen 6890, deepseek-ai 6738
- json o200k_base 6594, cl100k_base 6640, Qwen 6901, deepseek-ai 6817
- toon o200k_base 6612, cl100k_base 6667, Qwen 6934, deepseek-ai 6835
- envelope o200k_base 7327, cl100k_base 7316, Qwen 7577, deepseek-ai 7486
- DEFLATE written 3133, read 3441, bytes 8137

## Guess and bound

| Kind | Exact lower | Exact predictive length | Meaning lower | Sufficient description | Obligatory literal reads |
|---|---:|---:|---:|---:|---:|
| work order | 1.22 | 137.78 | 1.10 | 137.78 | 0.00 |
| progress | 6.58 | 148.20 | 6.45 | 139.97 | 4.83 |
| finding | 4.73 | 143.99 | 4.60 | 138.81 | 3.00 |
| question | 9.62 | 140.26 | 9.50 | 121.59 | 8.40 |
| answer | 7.18 | 145.88 | 7.05 | 139.71 | 5.20 |
| failure report | 14.36 | 147.52 | 14.23 | 122.66 | 12.33 |
| plan | 5.81 | 140.58 | 5.69 | 130.16 | 4.00 |
| correction | 4.20 | 144.38 | 4.07 | 141.52 | 2.67 |
| disagreement | 9.43 | 149.35 | 9.30 | 133.63 | 8.67 |
| numeric data | 9.88 | 142.30 | 9.75 | 134.37 | 3.60 |
| code change | 4.01 | 143.93 | 3.88 | 141.41 | 1.71 |
| history summary | 1.29 | 176.02 | 1.16 | 176.02 | 0.00 |

The exact predictive length is a surprise-code estimate for the whole string before compulsory duplication. The meaning estimate uses all ordinary source text plus the verbatim notice reads. Neither is an optimum. A separately varied neutral prefix adds one bit on each side to the conditional exact lower bound.

At the observed mean traffic difference the combined 252.0 setup tokens for two roles would be paid back after 34 messages if retained. Actual pages reload their instructions.

[Frozen selection](selection.json) · [Challenge](../../RECORDS.md) · [Delivery logs](../../RECORDS.md) · [Scores](result.json) · [Protocol](../PROTOCOL.md) · [Sources](../RIVALS.md)
