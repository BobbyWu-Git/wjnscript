# Rounds 1 to 8, with the reason for each decision

The [trial notebook](trials.md) has all ten rounds, sorted by result. This page keeps the older one, newest first, because it says why we kept or dropped an idea. Each trial name links to its measurements. Counts use o200k_base unless marked CLI. Arrows run from full to short. Reader order is Sol / Astra / Haiku where tested. A dash means unmeasured or unavailable. Credit estimates refer to reader calls. Earlier experiments often measured only the text handed over. Keep means useful in the stated setting, even when a test failed. Controls stay for comparison.

## Round 8 · The fewest tokens for a handover

The [handover test](../lab/round8/new/RESULTS.md) ran 20 new jobs with 40 handovers on Sol. Tokens are per handover, written plus read, without instructions, from normal writing to the trial. Right counts finished jobs. [The proof](../lab/PROOF.md) gives the lower limit for this kind of handover.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [One digit for three decisions](../lab/round8/new/RESULTS.md) | A shared code, and a program that writes it out and keeps warnings in full | 41.35 → 4.35 | 19 → 18 / 20 | 11.096 → 11.708 | Revise. 13% of Caveman ultra, goal was 10%. Two agents wrote a sentence in place of the digit. |
| [Programs on both sides](../lab/round8/new/RESULTS.md) | Records already on the machine, agents woken for warnings only | 41.35 → 1.58 | 19 → 20 / 20 | 11.096 → 0.376 | Keep where the facts are already recorded. No agent decides. |
| [Be brief](../lab/round8/new/RESULTS.md) | Two words | 41.35 → 31.65 | 19 → 19 / 20 | 11.096 → 7.831 | Control. Shorter than Caveman ultra here. |
| [Caveman ultra](../lab/round8/new/RESULTS.md) | The complete pinned skill in each start | 41.35 → 33.65 | 19 → 19 / 20 | 11.096 → 15.113 | Control. |
| [Say who delivers the warning](../lab/round8/diagnostic/RESULTS.md) | One more paragraph in the code, same jobs again | 41.35 → 3.58 | 19 → 20 / 20 | 11.096 → 9.173 | Keep testing. Reaches the proven minimum. Needs new jobs. |
| [Silence as an answer](../lab/PROOF.md) | A free end mark lets one answer be empty | 3.38 calculated | — | — | Drop. Silence can also mean a crash. |
| [Several decisions in one token](../lab/PROOF.md#second-reading) | Let five decisions wait and go together | 0.2 per decision and side, calculated | — | — | Tried in rounds 9 and 10. |

A [first run on 12 jobs](../lab/round8/dev/RESULTS.md) picked the design. It also shows what each idea saves by itself.

## Round 7 · Whole jobs

The [Talk test](../lab/round7/fresh/RESULTS.md) ran 20 new small jobs from start to finish on Sol. Tokens are CLI totals, from normal writing to the trial. Right counts finished jobs. The last four rows were made after the test and reuse its jobs, so they are hints, not proof.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [Talk](../lab/round7/fresh/RESULTS.md) | A 67-token text pasted into each agent | 1,314,526 → 1,342,696 | 20 → 19 / 20 | 7.833 → 8.886 | Revise. No saving. Agents asked each other about the format. |
| [Talk + Read](../lab/round7/fresh/RESULTS.md) | The same, and only the needed lines of each file | 1,314,526 → 1,292,982 | 20 → 20 / 20 | 7.833 → 6.794 | Keep testing. Fewest tokens, but one team job missed the tenth. |
| [Be brief](../lab/round7/fresh/RESULTS.md) | Two words | 1,314,526 → 1,314,553 | 20 → 20 / 20 | 7.833 → 7.823 | Control. No change. |
| [Caveman full](../lab/round7/fresh/RESULTS.md) | The complete pinned skill in each start | 1,314,526 → 1,414,399 | 20 → 18 / 20 | 7.833 → 13.450 | Control. Both misses are the style of replies to people. |
| [Caveman ultra](../lab/round7/fresh/RESULTS.md) | The same, shortest mode | 1,314,526 → 1,414,389 | 20 → 16 / 20 | 7.833 → 13.062 | Control. All four misses are the style of replies to people. |
| [No question about format](../lab/round7/trim/RESULTS.md) | Drop that sentence | 1,314,526 → 1,317,972 | 20 → 19 / 20 | 7.833 → 6.736 | Revise. The questions stopped. One builder subtracted twice. |
| [No question about format + Read](../lab/round7/trim/RESULTS.md) | The same with the file reader | 1,314,526 → 1,292,536 | 20 → 19 / 20 | 7.833 → 4.834 | Revise. Same mistake on another job. |
| [Final values alone](../lab/round7/value/RESULTS.md) | Send the new value, never the change | 1,314,526 → 1,317,408 | 20 → 20 / 20 | 7.833 → 6.051 | Keep as the text to try. Needs new jobs. |
| [Final values alone + Read](../lab/round7/value/RESULTS.md) | The same with the file reader | 1,314,526 → 1,291,978 | 20 → 20 / 20 | 7.833 → 5.414 | Keep testing. Needs new jobs. |

Before the test, [ten wordings and five ways to deliver a message](../lab/round7/IDEAS.md) were compared on small pieces, and two development runs picked the text: [first](../lab/round7/dev/RESULTS.md), [with a clearer tool order](../lab/round7/matched/RESULTS.md).

## Round 6 · Name what was left out

The [Audit test](../lab/round6/RESULTS.md) used ten new jobs, five of them with long background documents. Sol passed the accuracy target, Astra missed it by three answers. The second set to confirm it is incomplete, so there is no second score.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [Audit](../lab/round6/RESULTS.md) | Keep unusual groups and values near a limit, then name the kind, count and range of everything hidden | 418,884 → 60,607 / 417,956 → 58,794 | 195 → 194 / 198 → 193 | 23.206 → 6.026 / 113.017 → 40.957 | Keep. All 198 inserted rows survived. A range still can't say which row held a value. |

## Round 5 · One request per job

The [Focus test](../lab/round5/RESULTS.md) and [Ledger test](../lab/round5/second/RESULTS.md) used different fresh jobs. Both missed the accuracy target. The rest used older jobs or a controlled fixture. Pilot tokens are CLI totals and costs show setup + reading. Development selectors count body tokens on [round 4](../lab/round5/RACE.md).

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [Ledger](../lab/round5/second/RESULTS.md) | Keep exceptions to repeating layouts | 441,897 → 43,500 / 441,052 → 42,799 | 196 → 185 / 199 → 192 | 23.571 → 5.481 / 118.256 → 37.249 | Keep for navigation only. Hidden readings changed decisions. |
| [Focus](../lab/round5/RESULTS.md) | Rank evidence locally before reading | 443,395 → 52,141 / 442,210 → 51,039 | 179 → 171 / 194 → 171 | 24.526 → 4.942 / 118.576 → 40.093 | Keep for search only. Both missed links between records. |
| [Ledger development](../lab/round5/RACE.md) | Keep all distinct lines outside dense runs | 116,605 / 113,684 / 43,800 | — | — | Advance to fresh test. Vocabulary overlap alone cannot prove accuracy. |
| [Shortest complete commands first](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 25,045 | 194 → 183 | — | Drop as standalone. Many decisions fit in small transactions. One long table can lose all its evidence. |
| [Grammatical sentences](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 42,092 | 194 → 102 | — | Drop as standalone. Historical prose consumes the budget while terse measurements disappear. |
| [Two hops along shared names](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 19,153 | 194 → 125 | — | Drop as standalone. Entity links reach related records but rules without names are hard to recover. |
| [Median deviations by column](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 21,003 | 194 → 136 | — | Drop as standalone. Extreme values stand out. Ordinary values that determine a threshold are easy to lose. |
| [Changes between command versions](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 24,726 | 194 → 190 | — | Drop as standalone. Strongest of these eight. Updates keep revisions visible, but unique large commands may still be dropped. |
| [Marginal DEFLATE cost](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 46,876 | 194 → 181 | — | Drop as standalone. Rare text survives, including irrelevant high-entropy records. Highest cost on R4. |
| [Greedy cover of query words and pairs](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 18,120 | 194 → 96 | — | Drop as standalone. Cheapest on R4. Covering every term fails to supply complete premises. |
| [Subtract recurring layouts](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 25,782 | 194 → 182 | — | Drop as standalone. Keeps unique rows. It can still hide an unusual number inside a common layout. |
| [Frozen Focus](../lab/round5/RACE.md) | Select evidence from old jobs | 357,505 → 26,667 | 194 → 195 | — | Advance. Good on known jobs, yet joins failed on new jobs. |
| [Reconstruction and two repairs](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 328,342 + 50,819 | — → 37 /40 | 9.135 + 0.591 | Drop. Repairs cost more than the view. |
| [Rendered pages plus names and numbers](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 0 + 58,651 | — → 39 /40 | 0 + 0.972 | Drop. Pictures added input. |
| [Same names and numbers without pages](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 0 + 49,515 | — → 35 /40 | 0 + 0.539 | Control. Fewer facts survived. |
| [Contents, lookup program, then answer](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 0 + 98,281 | — → 38 /40 | 0 + 1.453 | Drop. Running the search program required a second prompt. |
| [Ten contemporaneous notes and brief](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 0 + 48,398 | — → 22 /40 | 0 + 0.439 | Drop. Notes missed later evidence. |
| [Predict questions, give sourced answers](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 117,786 + 50,360 | — → 39 /40 | 4.372 + 0.555 | Defer. Expensive setup needs repeated use. |
| [Packed evidence as text](../lab/round5/RACE.md) | Pilot on two jobs, setup + read | 0 + 51,184 | — → 38 /40 | 0 + 0.589 | Keep as the text control. |
| [Chess transpositions](../lab/round5/RACE.md) | Merge equivalent positions | 26,655 → 13,390 | — → 20/20 | — | Drop for general use. Merging equivalent fact orders alone leaves unrelated jobs. It missed the size goal. |
| [Court necessity](../lab/round5/RACE.md) | Remove redundant premises | 26,655 → 325 | — → 20/20 | — | Drop for general use. Cumulative deletion preserves the target fact map. It requires a correct map first. |
| [Teaching by contrast](../lab/round5/RACE.md) | Keep distinguishing witnesses | 26,655 → 239 | — → 20/20 | — | Drop for general use. Keeping the shortest witnesses against competing decisions was smallest. Enumerating all alternatives only works with a supplied decision rule here. |
| [Most recent lines](../lab/round5/DEVELOPMENT.md) | Earlier grading on the same jobs | 357,505 → 37,814 | 194 → 68 | — | Control. Lost answers on reused jobs. |
| [BM25](../lab/round5/DEVELOPMENT.md) | Earlier grading on the same jobs | 357,505 → 36,164 | 194 → 145 | — | Control. Lost answers on reused jobs. |
| [Caveman ultra](../lab/round5/DEVELOPMENT.md) | Earlier grading on the same jobs | 357,505 → 7,334 | 194 → 169 | — | Control. Lost answers on reused jobs. |
| [Plain model summary](../lab/round5/DEVELOPMENT.md) | Earlier grading on the same jobs | 357,505 → 17,266 | 194 → 192 | — | Control. Lost answers on reused jobs. |
| [Focus](../lab/round5/DEVELOPMENT.md) | Earlier grading on the same jobs | 357,505 → 26,667 | 194 → 196 | — | Advance. Regrading changed one mark. |
| [edges](../lab/round5/DEVELOPMENT.md) | Command boundaries | 34,987 | — | — | Diagnostic only. 96.8% answer vocabulary retained, no decision test. |
| [query](../lab/round5/DEVELOPMENT.md) | Ranked hits and neighbors | 23,948 | — | — | Diagnostic only. 92.1% answer vocabulary retained, no decision test. |
| [expand](../lab/round5/DEVELOPMENT.md) | Follow rare words | 26,585 | — | — | Diagnostic only. 95.8% answer vocabulary retained, no decision test. |
| [state](../lab/round5/DEVELOPMENT.md) | Latest assignments | 30,089 | — | — | Diagnostic only. 74.8% answer vocabulary retained, no decision test. |
| [arrival](../lab/round5/DEVELOPMENT.md) | Isolated outputs | 34,618 | — | — | Diagnostic only. 98.4% answer vocabulary retained, no decision test. |
| [shape](../lab/round5/DEVELOPMENT.md) | Mask IDs and numbers | 26,161 | — | — | Diagnostic only. 97.7% answer vocabulary retained, no decision test. |
| [combined](../lab/round5/DEVELOPMENT.md) | Merge state and shape with short outputs | 26,433 | — | — | Diagnostic only. 98.1% answer vocabulary retained, no decision test. |

## Round 4 · Notes on new jobs

[Paired scores](../lab/round4/RESULTS.md) cover the entire exchange. Each reader needed a second request on every job.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [Sol](../lab/round4/RESULTS.md) | Retain prose and retrieve details | 366,064 → 283,895 | 194 → 191 | 594,548 → 740,812 CLI | Drop as default. Repeat requests raised client totals. |
| [Astra](../lab/round4/RESULTS.md) | Retain prose and retrieve details | 365,160 → 278,987 | 194 → 195 | 574,122 → 696,988 CLI | Drop as default. Repeat requests raised client totals. |

## Round 3 · Folding and evidence lookup

[Literal cues](../lab/context3/RESULTS.md) made retrieval easy. Cued counts include the quiz but exclude replies. Free responses include both calls. The [offline replay](../lab/replay_context.py) checks exact restoration independently of the reading view.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [Caveman ultra on entire history](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 19,850 | 183/200/198 → 187/190/187 | — | Control. Larger input or fewer right than view plus search. |
| [TOON tables only](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 479,845 | 183/200/198 → 197/200/200 | — | Control. Larger input or fewer right than view plus search. |
| [Plain summary](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 14,166 | 183/200/198 → 172/174/168 | — | Control. Larger input or fewer right than view plus search. |
| [Drop older whole outputs](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 8,674 | 183/200/198 → 40/40/37 | — | Control. Larger input or fewer right than view plus search. |
| [View only](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 15,252 | 183/200/198 → 139/139/— | — | Control. Larger input or fewer right than view plus search. |
| [Plain summary plus same search](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 19,883 | 183/200/198 → 180/190/— | — | Control. Larger input or fewer right than view plus search. |
| [View matched to actual summary length plus search](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 19,887 | 183/200/198 → 196/197/— | — | Control. Larger input or fewer right than view plus search. |
| [Full view plus search](../lab/context3/RESULTS.md) | Cued retrieval comparison | 524,793 → 20,969 | 183/200/198 → 200/200/199 | — | Keep for literal searches. All three readers improved or tied. |
| [Free · Sol](../lab/context3/RESULTS.md) | Choose lookups without hints | 515,877 → 110,063 | 196 → 172 | — | Drop as automatic substitute. Missed searches and slower answers. |
| [Free · Astra](../lab/context3/RESULTS.md) | Choose lookups without hints | 515,727 → 68,280 | 199 → 192 | — | Drop as automatic substitute. Missed searches and slower answers. |
| [Free · Haiku](../lab/context3/RESULTS.md) | Choose lookups without hints | 515,906 → 128,236 | 169 → 151 | — | Drop as automatic substitute. Missed searches and slower answers. |
| [Frozen outline](../lab/context3/RESULTS.md) | Retain prose in the cold view | 9,846 | — | — | Screen only. 32 complete records visible. No independent grade for this screen. |
| [Unindented prose](../lab/context3/RESULTS.md) | Retain prose in the cold view | 17,902 | — | — | Screen only. 120 complete records visible. No independent grade for this screen. |
| [Multiple sentences](../lab/context3/RESULTS.md) | Retain prose in the cold view | 14,655 | — | — | Screen only. 120 complete records visible. No independent grade for this screen. |
| [Labeled records](../lab/context3/RESULTS.md) | Retain prose in the cold view | 14,606 | — | — | Screen only. 120 complete records visible. No independent grade for this screen. |
| [Rule vocabulary](../lab/context3/RESULTS.md) | Retain prose in the cold view | 14,930 | — | — | Screen only. 81 complete records visible. No independent grade for this screen. |
| [High word density](../lab/context3/RESULTS.md) | Retain prose in the cold view | 30,534 | — | — | Screen only. 120 complete records visible. No independent grade for this screen. |
| [Long paragraphs](../lab/context3/RESULTS.md) | Retain prose in the cold view | 13,995 | — | — | Screen only. 120 complete records visible. No independent grade for this screen. |
| [Rule or long change](../lab/context3/RESULTS.md) | Retain prose in the cold view | 15,877 | — | — | Screen only. 102 complete records visible. No independent grade for this screen. |
| [Combined](../lab/context3/RESULTS.md) | Retain prose in the cold view | 17,549 | — | — | Advance. 120 complete records visible. No independent grade for this screen. |
| [Reader-directed search](../lab/context3/directed.json) | Let readers choose searches on cued jobs | 33,495 / 33,369 | 183 → 198 / 200 → 190 | — | Drop. Extra selection cost and inconsistent gains. |
| [Notes on reused jobs](../lab/context3/RESULTS.md) | Keep prose without fetching | 515,877 → 22,961 / 515,727 → 22,824 | 196 → 199 / 199 → 198 | — | Advance to fresh cases. Filter tuned on these records. |
| [edges](../lab/context3/screen.json) | Screen view plus hits across all jobs | 18516 | — | — | Drop. Larger than outline. |
| [errors](../lab/context3/screen.json) | Screen view plus hits across all jobs | 16301 | — | — | Drop. Larger than outline. |
| [outline](../lab/context3/screen.json) | Screen view plus hits across all jobs | 14323 | — | — | Keep. Smallest served view. |
| [diff](../lab/context3/screen.json) | Screen view plus hits across all jobs | 19904 | — | — | Drop. Larger than outline. |
| [tables](../lab/context3/screen.json) | Screen view plus hits across all jobs | 19026 | — | — | Drop. Larger than outline. |
| [timeline](../lab/context3/screen.json) | Screen view plus hits across all jobs | 18599 | — | — | Drop. Larger than outline. |
| [hybrid](../lab/context3/screen.json) | Screen view plus hits across all jobs | 19026 | — | — | Drop. Larger than outline. |
| [indexed](../lab/context3/screen.json) | Screen view plus hits across all jobs | 15492 | — | — | Drop. Larger than outline. |

## Round 2 · Writing and shared state

[Message styles](../lab/general/TABLE.md) count one legend per run. Right answers compare with telegraphic English where graded. Earlier and later revisions reused the same jobs. The cost column for styles reports actual Haiku input where recorded. [Search notes](../lab/BENCHMARK.md) explain the cut and grid names.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [9,000 spellings](../lab/HANDOVERS.md) | Test 18 spellings for each of 500 meanings in context | 398 one-token picks | 331 recognized by all | — | Keep English where possible. It supplied 236 recognized picks. Only 10 of 40 punctuation signs agreed. Short forms helped verbs and code helped states. |
| [Languages and symbols](../lab/BENCHMARK.md) | Check worst counter in surrounding text | 404 Chinese and 384 emoji candidates averaged at least two | — | — | Drop blanket replacement. Some foreign phrases helped. Isolated glyph costs misled. |
| [Whole-line substitution](../lab/BENCHMARK.md) | Try 6,055 substitutions in position | 0 saved on ultra | — | — | Drop. One local gain failed to save on o200k. |
| [Statement deletion](../lab/BENCHMARK.md) | Delete each statement separately | — | 149/150 intact | — | Drop automatic deletion. 68 of 507 removals lost an answer. |
| [Probability estimate](../lab/BENCHMARK.md) | Predict the next token offline | 5,180 observed, 2,764 ideal estimate | — | — | Estimate only. A shared decoder has a cost. |
| [Full English at every turn](../lab/HANDOVERS.md) | Charge both peers for new input | 1,114,180 | — | — | Control. Different state or upstream input assumptions. |
| [English with indexed changes, first implementation](../lab/HANDOVERS.md) | Charge both peers for new input | 140,764 | — | — | Control. Different state or upstream input assumptions. |
| [English with compact changes](../lab/HANDOVERS.md) | Charge both peers for new input | 139,075 | — | — | Control. Different state or upstream input assumptions. |
| [Caveman ultra with compact changes](../lab/HANDOVERS.md) | Charge both peers for new input | 136,505 | — | — | Control. Different state or upstream input assumptions. |
| [Final text with one lost state per run](../lab/HANDOVERS.md) | Charge both peers for new input | 177,164 | — | — | Keep with shared state. Reset requires a snapshot. |
| [Both peers receive compact changes from the start](../lab/HANDOVERS.md) | Charge both peers for new input | 99,909 | — | — | Control. Different state or upstream input assumptions. |
| [ASCII snapshots](../lab/BENCHMARK.md) | Vary one shared-state rule | 1,367,427 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Changed slots](../lab/BENCHMARK.md) | Vary one shared-state rule | 190,181 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Immutable bodies](../lab/BENCHMARK.md) | Vary one shared-state rule | 155,031 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Chinese bodies](../lab/BENCHMARK.md) | Vary one shared-state rule | 175,578 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Mixed bodies](../lab/BENCHMARK.md) | Vary one shared-state rule | 154,893 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Expanded role words](../lab/BENCHMARK.md) | Vary one shared-state rule | 153,223 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Name declarations](../lab/BENCHMARK.md) | Vary one shared-state rule | 155,151 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [Deduplicate rules](../lab/BENCHMARK.md) | Vary one shared-state rule | 165,265 → 155,031 | — | — | Keep reuse. Full resends dominate the spelling differences. |
| [normalSol](../lab/general/TABLE.md) | Ordinary writing by Sol | 6357 | — | — | Control. Compare cost and accuracy. |
| [normalAstra](../lab/general/TABLE.md) | Ordinary writing by Astra | 6009 | — | — | Control. Compare cost and accuracy. |
| [normalHaiku](../lab/general/TABLE.md) | Ordinary writing by Haiku | 7477 | — | — | Control. Compare cost and accuracy. |
| [english](../lab/general/TABLE.md) | Telegraphic English | 5438 | 147/150/145 → 147/150/145 | 38026 | Control. Compare cost and accuracy. |
| [ultra](../lab/general/TABLE.md) | Caveman ultra | 5180 | 147/150/145 → 150/150/139 | 37412 | Control. Compare cost and accuracy. |
| [wenyan-ultra](../lab/general/TABLE.md) | Classical Chinese ultra | 6661 | 147/150/145 → 150/150/142 | 35670 | Control. Compare cost and accuracy. |
| [json](../lab/general/TABLE.md) | Named JSON fields | 9935 | 147/150/145 → 150/150/150 | 46549 | Control. Compare cost and accuracy. |
| [toon](../lab/general/TABLE.md) | Shared TOON columns | 8177 | 147/150/145 → 149/150/143 | 41810 | Control. Compare cost and accuracy. |
| [final](../lab/general/TABLE.md) | Restore disputed statements | 4778 | 147/150/145 → 148/150/141 | 36492 | Keep for handovers. Missed the size goal and lost answers. |
| [ascii](../lab/general/TABLE.md) | ASCII role signs | 6840 | 147/150/145 → 147/150/145 | 40721 | Drop. Larger than ultra. |
| [chinese](../lab/general/TABLE.md) | Chinese clauses | 8950 | — | — | Drop. Larger than ultra. |
| [mixed](../lab/general/TABLE.md) | Pick language per clause | 6825 | 147/150/145 → 147/150/147 | 40641 | Drop. Larger than ultra. |
| [group](../lab/general/TABLE.md) | Group roles | 6534 | — | — | Drop. Larger than ultra. |
| [column](../lab/general/TABLE.md) | Transpose roles | 6591 | — | — | Drop. Larger than ultra. |
| [alias](../lab/general/TABLE.md) | Word aliases | 6833 | — | — | Drop. Larger than ultra. |
| [phrase](../lab/general/TABLE.md) | Phrase aliases | 6833 | — | — | Drop. Larger than ultra. |
| [slots](../lab/general/TABLE.md) | Ordered slots | 6289 | — | — | Drop. Larger than ultra. |
| [r2slots](../lab/general/TABLE.md) | Free rewrite. slots | 4210 | 147/150/145 → 150/150/— | — | Development only. No independent fidelity pass. |
| [r2entity](../lab/general/TABLE.md) | Free rewrite. entity | 4387 | — | — | Development only. No independent fidelity pass. |
| [r2math](../lab/general/TABLE.md) | Free rewrite. math | 4418 | — | — | Development only. No independent fidelity pass. |
| [r2local](../lab/general/TABLE.md) | Free rewrite. local | 4572 | — | — | Development only. No independent fidelity pass. |
| [r2poly](../lab/general/TABLE.md) | Free rewrite. poly | 5014 | — | — | Development only. No independent fidelity pass. |
| [r2plain](../lab/general/TABLE.md) | Free rewrite. plain | 4561 | — | — | Development only. No independent fidelity pass. |
| [r2event](../lab/general/TABLE.md) | Free rewrite. event | 4095 | 147/150/145 → 149/150/— | — | Drop. Lost a numerical decision. |
| [r2decision](../lab/general/TABLE.md) | Free rewrite. decision | 4346 | — | — | Development only. No independent fidelity pass. |
| [uwords](../lab/general/TABLE.md) | Local substitution · words | 5180 | — | — | Drop. No o200k gain. |
| [uphrases](../lab/general/TABLE.md) | Local substitution · phrases | 5180 | — | — | Drop. No o200k gain. |
| [udigits](../lab/general/TABLE.md) | Local substitution · digits | 5180 | — | — | Drop. No o200k gain. |
| [uunits](../lab/general/TABLE.md) | Local substitution · units | 5180 | — | — | Drop. No o200k gain. |
| [ulogic](../lab/general/TABLE.md) | Local substitution · logic | 5180 | — | — | Drop. No o200k gain. |
| [uverbs](../lab/general/TABLE.md) | Local substitution · verbs | 5180 | — | — | Drop. No o200k gain. |
| [ugreedy](../lab/general/TABLE.md) | Local substitution · greedy | 5180 | — | — | Drop. No o200k gain. |
| [ujoint](../lab/general/TABLE.md) | Local substitution · joint | 5180 | — | — | Drop. No o200k gain. |
| [cut0](../lab/general/TABLE.md) | Remove redundancy with numeric fallback | 5163 | — | — | Development only. No independent fidelity pass. |
| [cut1](../lab/general/TABLE.md) | Equations with numeric fallback | 4828 | 147/150/145 → 150/150/— | — | Advance to line search. Strong practice result. |
| [cut2](../lab/general/TABLE.md) | English contractions with numeric fallback | 4988 | — | — | Development only. No independent fidelity pass. |
| [cut3](../lab/general/TABLE.md) | Multilingual swaps with numeric fallback | 4927 | — | — | Advance to line search. Strong practice size. |
| [cut4](../lab/general/TABLE.md) | Drop implied words with numeric fallback | 4928 | — | — | Development only. No independent fidelity pass. |
| [cut5](../lab/general/TABLE.md) | Pack adjacent words with numeric fallback | 5039 | — | — | Development only. No independent fidelity pass. |
| [cut6](../lab/general/TABLE.md) | Group entities with numeric fallback | 5009 | — | — | Development only. No independent fidelity pass. |
| [cut7](../lab/general/TABLE.md) | Shorten prerequisites with numeric fallback | 4909 | — | — | Development only. No independent fidelity pass. |
| [front](../lab/general/TABLE.md) | Best line across cuts | 4665 | 147/150/145 → 150/150/— | — | Restore four cases. Review found meaning changes. |
| [rUslots](../lab/general/TABLE.md) | From ultra. slots | 5163 | — | — | Development only. No independent fidelity pass. |
| [rUentity](../lab/general/TABLE.md) | From ultra. entity | 4744 | — | — | Development only. No independent fidelity pass. |
| [rUmath](../lab/general/TABLE.md) | From ultra. math | 4851 | — | — | Development only. No independent fidelity pass. |
| [rUlocal](../lab/general/TABLE.md) | From ultra. local | 4855 | — | — | Development only. No independent fidelity pass. |
| [rUpoly](../lab/general/TABLE.md) | From ultra. poly | 4888 | — | — | Development only. No independent fidelity pass. |
| [rUplain](../lab/general/TABLE.md) | From ultra. plain | 4973 | — | — | Development only. No independent fidelity pass. |
| [rUevent](../lab/general/TABLE.md) | From ultra. event | 4931 | — | — | Development only. No independent fidelity pass. |
| [rUdecision](../lab/general/TABLE.md) | From ultra. decision | 4875 | — | — | Development only. No independent fidelity pass. |
| [wave3a](../lab/general/TABLE.md) | Line choice · worst | 4665 | — | — | Development only. No independent fidelity pass. |
| [wave3b](../lab/general/TABLE.md) | Line choice · sum | 4663 | — | — | Development only. No independent fidelity pass. |
| [wave3c](../lab/general/TABLE.md) | Line choice · relative | 4666 | — | — | Development only. No independent fidelity pass. |
| [wave3d](../lab/general/TABLE.md) | Line choice · Pareto | 4665 | — | — | Development only. No independent fidelity pass. |
| [wave3e](../lab/general/TABLE.md) | Line choice · o200k | 4662 | — | — | Development only. No independent fidelity pass. |
| [wave3f](../lab/general/TABLE.md) | Line choice · cl100k | 4663 | — | — | Development only. No independent fidelity pass. |
| [wave3g](../lab/general/TABLE.md) | Line choice · Qwen | 4663 | — | — | Development only. No independent fidelity pass. |
| [wave3h](../lab/general/TABLE.md) | Line choice · DeepSeek | 4671 | — | — | Development only. No independent fidelity pass. |
| [micro4a](../lab/general/TABLE.md) | Spacing and units · worst | 4731 | — | — | Development only. No independent fidelity pass. |
| [micro4b](../lab/general/TABLE.md) | Spacing and units · sum | 4729 | — | — | Development only. No independent fidelity pass. |
| [micro4c](../lab/general/TABLE.md) | Spacing and units · relative | 4730 | — | — | Development only. No independent fidelity pass. |
| [micro4d](../lab/general/TABLE.md) | Spacing and units · Pareto | 4729 | — | — | Development only. No independent fidelity pass. |
| [micro4e](../lab/general/TABLE.md) | Spacing and units · o200k | 4731 | — | — | Development only. No independent fidelity pass. |
| [micro4f](../lab/general/TABLE.md) | Spacing and units · cl100k | 4731 | — | — | Development only. No independent fidelity pass. |
| [micro4g](../lab/general/TABLE.md) | Spacing and units · Qwen | 4731 | — | — | Development only. No independent fidelity pass. |
| [micro4h](../lab/general/TABLE.md) | Spacing and units · DeepSeek | 4731 | — | — | Development only. No independent fidelity pass. |
| [micro4](../lab/general/TABLE.md) | Spacing and units · combined | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5a](../lab/general/TABLE.md) | Spacing and units · worst | 4725 | — | — | Development only. No independent fidelity pass. |
| [micro5b](../lab/general/TABLE.md) | Spacing and units · sum | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5c](../lab/general/TABLE.md) | Spacing and units · relative | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5d](../lab/general/TABLE.md) | Spacing and units · Pareto | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5e](../lab/general/TABLE.md) | Spacing and units · o200k | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5f](../lab/general/TABLE.md) | Spacing and units · cl100k | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5g](../lab/general/TABLE.md) | Spacing and units · Qwen | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5h](../lab/general/TABLE.md) | Spacing and units · DeepSeek | 4726 | — | — | Development only. No independent fidelity pass. |
| [micro5](../lab/general/TABLE.md) | Spacing and units · combined | 4725 | — | — | Development only. No independent fidelity pass. |

## Round 1 · Structured jobs

[Four batches](../lab/STRUCTURED.md) tested fixed fields against terse English. The same keys were used for both readers.

| Trial | Idea | Tokens | Right | Cost | Decision and reason |
|---|---|---:|---|---|---|
| [Terse English](../lab/STRUCTURED.md) | Send jobs in batches | 1,030 | 400/400 → 400 / 400 | — | Control. More tokens than short form. |
| [Minified JSON](../lab/STRUCTURED.md) | Send jobs in batches | 1,893 | 400/400 → 399 / 400 | — | Control. More tokens than short form. |
| [TOON](../lab/STRUCTURED.md) | Send jobs in batches | 1,038 | 400/400 → 400 / 400 | — | Control. More tokens than short form. |
| [WJNscript short form](../lab/STRUCTURED.md) | Send jobs in batches | 606 | 400/400 → 400 / 400 | — | Keep for repeated schemas only. |
| [One job](../lab/STRUCTURED.md) | Pay legend immediately | 62–64% more | — | — | Drop. No opportunity to share overhead. |
| [Fragment baseline](../lab/STRUCTURED.md) | Tighten English after the test | 861 → 606 | — | — | Sensitivity only. Savings fell below the target. |
| [Shared legend](../lab/STRUCTURED.md) | Teach once for the whole set | 516 | — | — | Keep for stable groups. Both peers need the legend. |

## What we know now

- [Routine rows](../lab/round5/second/DIAGNOSIS.md) can hide the only value that changes a decision.
- [Literal clues](../lab/context3/RESULTS.md) make retrieval look better than open questions do.
- [Repeat requests](../lab/round4/RESULTS.md) can cost more than reading the original.
- [Shared state](../lab/HANDOVERS.md) saves input while both peers remember it.
- [An exact archive](../lab/context3/README.md) lets you check a lossy reading view.

## Still open

No completed trial here tests these combinations.

- Keep both rows on either side of each explicitly stated limit and test on new measurement logs.
- Reserve a fixed part of the budget for the second record in each cross-table join.
- Add a per-column omission count and ask readers to abstain when an exact total depends on hidden rows.
