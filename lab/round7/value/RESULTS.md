# Sending a replacement once

During the [first diagnostic](../trim/RESULTS.md), two builders applied an adjustment a second time. On the poster review 57 was supposed to become 50. The reviewer included both 50 and the instruction to subtract seven. The builder returned 43. On the tray review the builder returned 18 instead of 25.

The [final-value instruction](TALK.txt) explicitly requests a replacement as the final value alone. It also shortens other wording. These are new executions on the same twenty projects with the same comparison receipts. Because the wording was chosen after examining failures, these figures are exploratory and do not replace the [original result](../fresh/RESULTS.md).

| Approach | Correct | Client | Read | Written | Credits | Coordination | Share of ultra | Without paste | Questions | Additional turns |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 20/20 | 1,314,526 | 35,356 | 448 | 7.833 | 4,259 | 5.14% | 4,259 | 0 | 0 |
| Be brief | 20/20 | 1,314,553 | 35,493 | 388 | 7.823 | 4,331 | 5.23% | 4,199 | 0 | 0 |
| Caveman full | 18/20 | 1,414,399 | 135,393 | 400 | 13.450 | 82,820 | 100.04% | 4,192 | 0 | 0 |
| Caveman ultra | 16/20 | 1,414,389 | 135,376 | 349 | 13.062 | 82,783 | 100.00% | 4,155 | 0 | 0 |
| WJNscript TALK | 19/20 | 1,342,696 | 40,360 | 789 | 8.886 | 8,720 | 10.53% | 5,705 | 18 | 1 |
| TALK + READ | 20/20 | 1,292,982 | 13,841 | 623 | 6.794 | 7,513 | 9.08% | 4,565 | 8 | 0 |
| One deletion | 19/20 | 1,317,972 | 38,754 | 422 | 6.736 | 6,907 | 8.34% | 4,223 | 0 | 0 |
| One deletion + READ | 19/20 | 1,292,536 | 13,328 | 432 | 4.834 | 6,952 | 8.40% | 4,268 | 0 | 0 |
| Final value | 20/20 | 1,317,408 | 38,316 | 302 | 6.051 | 6,428 | 7.76% | 4,008 | 0 | 0 |
| Final value + READ | 20/20 | 1,291,978 | 12,878 | 314 | 5.414 | 6,450 | 7.79% | 4,030 | 0 | 0 |

- Final value met the 10% threshold on 12/12 team jobs. Without the style instructions the coordination count was 96.46% of ultra. The replies alone took 107 tokens against 186 for ultra. Human answers passed 4/4. Failed jobs — none. [Counts](../value/result.json) · [Replies](../value/fresh/runs).
- Final value + READ met the 10% threshold on 12/12 team jobs. Without the style instructions the coordination count was 96.99% of ultra. The replies alone took 119 tokens against 186 for ultra. Human answers passed 4/4. Failed jobs — none. [Counts](../value_read/result.json) · [Replies](../value_read/fresh/runs).

Use `python -B -S r7_value.py talk` and `python -B -S r7_value.py both` to verify recorded data in separate processes. See the [counting method](../METHOD.md).
