# Practice search

These are local, correct-choice simulations over 12 development jobs. Each protects all literal notices. The counts assume exact execution, omit setup and use new message content. They are not measured client costs. Every row is defined in [the program](../r9_race.py).

| Strategy | Wakes | o200k | cl100k | Qwen | DeepSeek | Waiting ticks |
|---|---:|---:|---:|---:|---:|---:|
| Offline interval packing | 30 | 67 | 68 | 68 | 67 | 27 |
| Flush full queue immediately | 30 | 67 | 68 | 68 | 67 | 32 |
| One code at deadline | 30 | 67 | 68 | 68 | 67 | 47 |
| Warning with receiver expansion | 30 | 146 | 157 | 157 | 158 | 47 |
| Warning with sender reduction | 30 | 146 | 157 | 157 | 158 | 47 |
| Warning with full names | 30 | 225 | 246 | 246 | 249 | 47 |
| Two-sided joint coding | 35 | 67 | 68 | 68 | 67 | 47 |
| Concatenate sheet codes | 35 | 85 | 86 | 86 | 85 | 47 |
| Batch positional text | 35 | 199 | 200 | 200 | 199 | 47 |
| Batch names | 35 | 225 | 246 | 246 | 249 | 47 |
| Urgent desk, eager filing | 48 | 85 | 86 | 86 | 85 | 0 |
| Bundle register verification | 50 | 1521 | 1518 | 1756 | 1521 | 47 |
| One letter per sheet | 53 | 85 | 86 | 86 | 85 | 0 |
| Receiver expands a letter | 53 | 152 | 163 | 163 | 162 | 0 |
| Sender uses names, relay packs | 53 | 152 | 163 | 163 | 162 | 0 |
| Shared alternatives, transmit positions | 53 | 181 | 182 | 182 | 181 | 0 |
| Consume register locally | 53 | 219 | 240 | 240 | 239 | 0 |
| React only to failed test | 56 | 543 | 558 | 618 | 557 | 0 |
| Transmit positional register | 77 | 603 | 624 | 842 | 623 | 0 |
| Machine writes, human verifies | 77 | 1515 | 1512 | 1750 | 1511 | 0 |
| Reconstruct from diff | 77 | 2811 | 2784 | 3260 | 2783 | 0 |
| Transmit keyed object | 77 | 3483 | 3504 | 3980 | 3599 | 0 |
| Copy source prose | 77 | 34893 | 34974 | 37160 | 34793 | 0 |
| One message per field | 101 | 133 | 134 | 134 | 133 | 0 |

The order is lexicographic by wakes, token counts and delay. The first four inform the combined approach. Offline packing sees future arrival times and only supplies a bound on delay. In the two-sheet workflow the second sheet is known to be the last. A live service can flush immediately on that fact. The deadline variant instead waits on a final singleton. An early warning always flushes. The measurements of model performance are separate.

[Measured race](dev/RESULTS.md) · [Frozen jobs](new/RESULTS.md)
