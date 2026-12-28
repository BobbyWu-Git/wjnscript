# What happens if the agent stops asking about format?

The [frozen instruction](../TALK.txt) said “Ask for the reply format.” On routing job 01 the agents started asking each other how to respond. A downstream agent returned an example template in place of the destination. The job failed even after a clarification.

After seeing the failure we removed just that sentence. The [revised text](TALK.txt) was tested on the **same twenty projects** with fresh contexts. We reused the control receipts and collected a separate blind review for the four human answers. Both TALK alone and TALK + READ were rerun with this same deletion. A change in results can also reflect sampling and cache variation. This is a diagnostic, not another independent confirmation.

| Version | Correct | CLI tokens | Visible exchange | Credits | Coordination | Share of ultra | Without setup | Questions | Extra turns |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 20/20 | 1,314,526 | 35,804 | 7.833 | 4,259 | 5.14% | 4,259 | 0 | 0 |
| Be brief | 20/20 | 1,314,553 | 35,881 | 7.823 | 4,331 | 5.23% | 4,199 | 0 | 0 |
| Ultra | 16/20 | 1,414,389 | 135,725 | 13.062 | 82,783 | 100.00% | 4,155 | 0 | 0 |
| Frozen TALK | 19/20 | 1,342,696 | 41,149 | 8.886 | 8,720 | 10.53% | 5,705 | 18 | 1 |
| One deletion | 19/20 | 1,317,972 | 39,176 | 6.736 | 6,907 | 8.34% | 4,223 | 0 | 0 |
| Frozen TALK + READ | 20/20 | 1,292,982 | 14,464 | 6.794 | 7,513 | 9.08% | 4,565 | 8 | 0 |
| One deletion + READ | 19/20 | 1,292,536 | 13,760 | 4.834 | 6,952 | 8.40% | 4,268 | 0 | 0 |

The amended instruction met the tenth threshold on 12 of 12 team jobs. Excluding both style texts leaves 101.64% of ultra’s coordination tokens. The program wrote 220 peer tokens against 186 for ultra. Question counts include any emitted reply containing a question mark or starting with Clarify. Only an explicit clarification triggered an extra turn.

With READ, the amended instruction met the tenth threshold on 12 of 12 jobs. Its coordination count without setup was 102.72% of ultra, and its direct replies used 243 tokens.

The revised TALK run failed the poster review. The reviewer supplied both the new limit of 50 and the reduction of 7 from 57. The builder subtracted 7 again, producing 43. This is a reason to specify the final value directly when it is sufficient.

[TALK + READ receipts](../trim_read/fresh/runs) · [TALK + READ counts](../trim_read/result.json) · [TALK receipts](fresh/runs) · [Per-job counts](result.json) · [Original study](../fresh/RESULTS.md). Use `python -B -S r7_trim.py` and `python -B -S r7_trim_read.py` as separate processes to verify the diagnostics offline.
