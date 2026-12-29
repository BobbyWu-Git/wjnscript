# Parallel search and independent challenge

All prompts were synthetic scheduling problems. No held-out cases, private testimony, scoring keys, project files or session text were sent to the cloud pool. Thirty-six different existing Codex cloud threads were used at medium effort. The original 24 orders started from different approaches, including queue capacity, deadlines, event replay, priority, coding, backpressure, private joins and shortest paths. Each had to return a concrete trace. No worker launched tools. The four highest-ranked schedules were supplied to four new synthesis threads. Eight more threads tried to break the winner. Their [de-identified responses](cloud.json) retain times and reported usage. Those cloud receipts report zero tokens, so their actual cost is unknown.

## What converged

| Stage | Responses | Valid schedules | Wakes over 12 practice jobs | Messages | Sum of waiting ticks | Median seconds |
|---|---:|---:|---:|---:|---:|---:|
| Search | 24 | 24 | 30 | 15 | 27 for 23 designs, 32 for one | 10.568 |
| Synthesis | 4 | 4 | 30 | 15 | 27 for three designs, 32 for one | 6.676 |
| Challenge | 8 | — | — | — | Lookahead counterexample | 6.117 |

The 24 responses converged to just two distinct timelines. They are not 24 independent improvements. [The separate executable race](SEARCH.md) compares 24 different ways to assign work, deliver reports, group decisions and encode them. Both exercises used the same four observed arrival and alert patterns, occurring 6, 1, 2 and 3 times in practice. A validator checked releases, tick order, deadlines, exact sheet coverage, agreement between inspection and filing, and urgent holds. Among eligible schedules it ranked by wakes, then messages, then delay, then original index. The finalists had indices 0, 1, 2 and 3. Index 0 of the mixes won on the same rule.

## What broke

At tick zero two traces look identical. One gets the second sheet at tick three, the other at tick seven. Immediately sending the first sheet when the second will be late requires foreknowledge. Two challenge replies identified that counterexample and a third qualified the optimum accordingly.

The live policy waits until it sees a second arrival, a warning, the five-tick deadline, or an explicit end of work. It accepts five extra waiting ticks over the twelve jobs. That is 32 ticks instead of 27, with the same 30 wakes and 15 messages in the idealized merged schedule. The alphabet-size objection is addressed by testing all sixteen literal letters on every counter. Test and operator text never travel in the letter.

The cloud scheduling study cannot replace a client bill. Reserved jobs and keys stay out of that pool, which also lacks usable billing receipts here. The [measured comparison](new/RESULTS.md) uses separately metered Codex CLI inference. It grades the actual register, choices, bin files and holds on the local machine.
