# How much can exact names and forecasts buy?

Even with every bank together, the cheapest exact parse cost 1388 written and 1549 read, or 2937 against 3,509 (16.30% saved). It misses 2,456. The forecast itself would cost another 584 tokens to write. No new model calls or test data.

This is a best case for replacing **contiguous token sequences**. Each occurrence of any already-known sequence costs one token regardless of its length or position. There are no definition, forecast, reset, instruction, lookup or attention fees. Even a selector that knows the next message perfectly is allowed. It cannot replace a first-time literal except by a matching shared sequence. Notices pass in full. The sender and reader both work directly in the reference language. If either needs expanded prose, substitute its original 1,674 or 1,835 for that side.

## Why this is a bound

Work in a fixed per-line o200k tokenization. Send a literal for one or a contiguous match of length at least two for one. No merging across actions. The empty suffix costs zero. Each admissible first action costs one plus the best cost of the suffix after it. The alternatives cover every first action and the suffix has no dependency on the chosen parse, so induction on remaining length proves optimality. A union contains every component’s actions. Counting more generous reference permissions can only decrease this minimum. The separate forward pass also counts distinct address parses, including dominated ones. The count of notices here is the difference between actual full and ordinary ultra text.

An independent exhaustive walk checked optimal price and parse count on 1,008 binary target/history pairs. All 48 window/price/minimum combinations across two source styles reconstruct their input tokens. The two recurrences agree on unbounded previous lines. This proves a limit only under the stated cost model. Changing token boundaries, paraphrase, noncontiguous inference, new side information and predicting facts instead of strings are outside it. The source itself got 45/50 when read. No semantic result follows from exact token recovery.

| Bank or mix | Native writer | Native reader | Minimum total | Saving |
|---|---:|---:|---:|---:|
| all previous turns | 1416 | 1577 | 2993 | 14.71% |
| other speech acts | 1452 | 1613 | 3065 | 12.65% |
| completed blocks | 1457 | 1618 | 3075 | 12.37% |
| latest half | 1478 | 1639 | 3117 | 11.17% |
| odd distance | 1482 | 1643 | 3125 | 10.94% |
| even distance | 1491 | 1652 | 3143 | 10.43% |
| earlier half | 1496 | 1657 | 3153 | 10.15% |
| evidence and measurements | 1554 | 1715 | 3269 | 6.84% |
| one nearest by token overlap | 1555 | 1716 | 3271 | 6.78% |
| current block | 1573 | 1734 | 3307 | 5.76% |
| same speech act | 1594 | 1755 | 3349 | 4.56% |
| plans and open questions | 1598 | 1759 | 3357 | 4.33% |
| all corrections | 1622 | 1783 | 3405 | 2.96% |
| initial commitment | 1625 | 1786 | 3411 | 2.79% |
| all scheduled guesses | 1627 | 1788 | 3415 | 2.68% |
| two speakers back | 1632 | 1793 | 3425 | 2.39% |
| longest previous turn | 1634 | 1795 | 3429 | 2.28% |
| last work order | 1637 | 1798 | 3435 | 2.11% |
| past summaries | 1638 | 1799 | 3437 | 2.05% |
| previous turn | 1646 | 1807 | 3453 | 1.60% |
| shortest previous turn | 1666 | 1827 | 3493 | 0.46% |
| blind contemporaneous guess | 1670 | 1831 | 3501 | 0.23% |
| least similar | 1673 | 1834 | 3507 | 0.06% |
| premise | 1674 | 1835 | 3509 | 0.00% |
| all previous turns + other speech acts | 1416 | 1577 | 2993 | 14.71% |
| all previous turns + completed blocks | 1416 | 1577 | 2993 | 14.71% |
| all previous turns + latest half | 1416 | 1577 | 2993 | 14.71% |
| other speech acts + completed blocks | 1426 | 1587 | 3013 | 14.14% |
| other speech acts + latest half | 1437 | 1598 | 3035 | 13.51% |
| completed blocks + latest half | 1425 | 1586 | 3011 | 14.19% |
| Union of all 24 | 1388 | 1549 | 2937 | 16.30% |

## Per kind

These are optimistic exact costs on the same 50 practice turns. The fractional conditional stress floor charges the isolated notices and independent decimal digits. A lower envelope above the gate closes this family without commissioning readers.

|Kind|Turns|Ultra|Optimistic union|Conditional floor|Gap|
|---|---:|---:|---:|---:|---:|
|work order|4|68.00|57.50|0.84|56.66|
|progress|4|69.00|61.50|0.63|60.87|
|finding|4|68.00|56.50|3.03|53.47|
|question|4|60.50|53.50|12.74|40.76|
|answer|5|68.00|54.80|0.93|53.87|
|failure report|4|60.50|54.00|13.42|40.58|
|plan|4|72.00|56.00|0.63|55.37|
|correction|4|72.25|57.25|2.99|54.26|
|disagreement|4|61.00|53.50|10.92|42.58|
|numeric data|4|82.00|63.50|1.90|61.60|
|code change|5|86.80|72.80|1.60|71.20|
|history summary|4|70.50|61.50|0.95|60.55|
|All|50|70.18|58.74|4.10|54.64|

[Inputs and prices](ideal.json) · [Detailed parses by bank](memory.json) · [Practice controls](../r13/RESULTS.md)
