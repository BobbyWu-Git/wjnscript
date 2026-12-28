# When folding works

Use WJNscript for long, repetitive tool histories when the reader can recover evidence **in the same request**. Keep short instructions, human decisions and exceptions in the reader's working context. Exact storage and correct answers are different tests. The first passed on all 20 histories. The second depended heavily on how evidence could be located.

## Initial test · literal evidence anchors

Each history contains command output, versions of files, tables, timestamps, IDs, policy changes and test reruns. The projects share one harness. The folder never saw answers. The query adapter searches for the exact backtick words in the questions, which makes this a favorable retrieval test. Ten initial histories contain 518,147 o200k tokens. With 140 local searches the view plus fetched evidence used 14,323. There were no extra model calls for this lookup policy.

| Method | Text including lookups | With common quiz | Sol | Astra | Haiku |
|---|---:|---:|---:|---:|---:|
| Full | 518,147 | 524,793 | 183 | 200 | 198 |
| Caveman ultra on entire history | 13,204 | 19,850 | 187 | 190 | 187 |
| TOON tables only | 473,199 | 479,845 | 197 | 200 | 200 |
| Plain summary | 7,520 | 14,166 | 172 | 174 | 168 |
| Drop older whole outputs | 2,028 | 8,674 | 40 | 40 | 37 |
| View only | 8,606 | 15,252 | 139 | 139 | — |
| Plain summary plus same search | 13,237 | 19,883 | 180 | 190 | — |
| View matched to actual summary length plus search | 13,241 | 19,887 | 196 | 197 | — |
| Full view plus search | 14,323 | 20,969 | **200** | **200** | **199** |

Scores are out of 200. The compact arm used 2.76% of the original text or 4.00% including the questions. Across all four counters the compact text used 14,323 / 14,300 / 16,098 / 15,133 versus 518,147 / 513,955 / 598,251 / 561,494. Each search phrase, the returned excerpts and the request wrapper are included. On the two check histories, all three readers scored 40/40 on both full and folded. These figures do not transfer to unconstrained work.

Astra wrote the plain summaries and the Caveman responses in fresh sessions, without the quiz. [Caveman](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md) received the complete text and the pinned ultra instructions. We count the resulting reading context, excluding the cost of generating a summary, which favors the model-based controls. The TOON variant replaces only homogeneous JSON tables and verifies that they parse back. The recent-output comparator preserves the brief and newest whole tool results that fit, often well below budget. This is a proxy, not a measurement of a vendor's compaction process.

The plain summaries landed below the requested budget. The two same-search rows cap each view to the smaller available size before adding the same evidence. Splits and token boundaries explain a four-token difference over ten histories. The view lost some final text in this control. The automatic adapter used 693 tokens of search strings, 4,984 tokens of hits, and 40 tokens of surrounding labels and boundary effects beyond the view. When readers chose the searches on this original quiz, Sol scored 198/200 on 33,495 tokens and Astra 190/200 on 33,369. Those totals charge both full prompts and the selector output.

Sol case 04 in full context returned only six valid choices. Missing choices counted wrong. Excluding that case gives 179/180 full versus 180/180 folded on Sol. Haiku's three short rivals were batched across different cases to limit calls. Four recent-output responses had formatting errors. The other Haiku arms used one case per call. No response was resampled for a better score.

## Stress test · no anchors and no choices

The codec was committed before the new histories were created. Each of ten projects used 27 real offline commands around a fictional job and a Python standard-library module. Each included an intentional failure, a source change and a successful rerun. Actual command outputs, exit codes, durations and checksums are in [the evidence directory](unseen/evidence/). We normalized machine paths and removed public contact strings. The ten histories total 510,371 o200k tokens.

Each job has 12 independent work records, including an outdated rule and a later correction. The first question is always “What do you do next?” without hints. Each case contains five actions, five questions requiring combined facts, five paraphrases, and five unanswerable questions in shuffled order after the first. Readers wrote short answers with no options. They chose up to 18 lookups from a preview, receiving up to six literal hits per term or a requested block or line range. A request was capped at 3,600 characters. Rereading the preview, lookup strings, missed requests, data returned, both prompts, questions and answers are counted. These totals are intentionally more comprehensive than the first table.

| Reader | Full → folded correct | Full → folded tokens | Lookups / misses | Median full → folded time |
|---|---:|---:|---:|---:|
| Sol | 196 → 172 | 515,877 → 110,063 | 167 / 14 | 45.70 → 65.63 s |
| Astra | 199 → 192 | 515,727 → 68,280 | 162 / 31 | 10.35 → 16.91 s |
| Haiku | 169 → 151 | 515,906 → 128,236 | 173 / 31 | 15.66 → 43.98 s |

**All three missed the two-answer tolerance.** Even the best retrieval pair, Astra, lost seven answers. Times include wall-clock latency and rate-limit retries. Jobs ran concurrently. The per-case latency of a paired call is its whole wait. Token totals charge each paired prompt and reply once. Treat times as observed waiting times, not isolated model speeds.

| Correct out of 50 | Sol | Astra | Haiku |
|---|---:|---:|---:|
| Action | 50 → 40 | 49 → 48 | 36 → 38 |
| Combine records | 48 → 39 | 50 → 45 | 40 → 28 |
| Paraphrase | 50 → 44 | 50 → 49 | 45 → 37 |
| Absent fact | 48 → 49 | 50 → 50 | 48 → 48 |
| First action alone, out of 10 | 10 → 8 | 10 → 8 | 6 → 6 |

The missing-detail questions reward appropriate abstention. A high score on them alone does not establish that a reader can find existing evidence. In the planner case, for example, retrieval missed the updated room count and the exact remaining approval. The two combined-fact losses cannot be repaired by looking at syntax alone.

Blind Astra grading compared distinct answers in random order against a prewritten rationale. A model judge can err, especially on partial answers. No labels identifying model or treatment were shown. Sol's full reply on 08 contained 19 answers. Haiku's on 10 contained 21. Positional scoring kept the first 20 and counted missing answers wrong. Removing both cases for all readers still gives 159 → 136, 159 → 154 and 146 → 124 out of 160. Haiku used one large history per full call and two independent cases per selector and answer call. This grouping can affect the results. The original set used 40 Haiku calls and this test used 20.

## Whole-run costs

The numbers above describe text or measured exchanges. A workflow that carries a large pre-existing conversation into every request needs a second calculation.

For H jobs, N further requests **per job**, B unrelated input tokens per ordinary request and C total input tokens per extra model lookup, let F and V be aggregate original and served text. If the same text remains active throughout, whole-run input is (N + 1) × (H × B + F) in full and (N + 1) × (H × B + V) + K × C folded. K counts extra model requests, not local dictionary searches. The price of an extra request is all-inclusive. Do not add the same request twice. The formula assumes all retrieved evidence stays resident, no compaction, constant background and no incremental caching discounts.

Example using ten jobs, B = C = 100,000. These are scenarios, not observed billing totals.

| Further requests per job | Full input | Inline retrieval | One extra per job | One extra per search |
|---:|---:|---:|---:|---:|
| 0 | 1,518,147 | 1,014,323 | 2,014,323 | 15,014,323 |
| 3 | 6,072,588 | 4,057,292 | 5,057,292 | 18,057,292 |
| 10 | 16,699,617 | 11,157,553 | 12,157,553 | 25,157,553 |
| 30 | 47,062,557 | 31,444,013 | 32,444,013 | 45,444,013 |

Run `python context_cost.py --background 100000 --carry 100000 --further 0 3 10 30` with your own values. When the background is large, local indexed lookup in the same request is the useful design. A separate request per missing line can be worse than sending the original.

## Fit by workload

| Initial set, o200k | Original | View plus hits | Practical reading |
|---|---:|---:|---|
| Bulk records | 111,623 | 389 | Useful for sparse lookups, poor for reading every row |
| Test runs | 111,668 | 1,398 | Prefer failures and changed results over repeated passes |
| JSON tables | 87,905 | 934 | Fetch complete matched rows before arithmetic |
| Timed events | 68,581 | 1,923 | Keep order and time differences, retrieve the actual events |
| Source reads | 61,706 | 562 | Navigation only. Unfold before a complete review |
| File listings | 38,464 | 722 | Useful for long repeated trees |
| Configuration versions | 31,471 | 1,134 | Keep both versions and compare changes |
| Exactly repeated lines | 1,145 | 292 | Counts retain multiplicity, though order can still matter |
| Short notes | 4,709 | 4,657 | Little benefit |
| Original instructions | 875 | 915 | Longer after indexing. Keep them intact |

Per-kind costs approximate by tokenizing lines separately. An additional 1,357 tokens of headers and search addresses are not assigned to categories. These are size results, not evidence that an omitted source line was irrelevant.

The eight predeclared view policies were screened on cases 01–08. Outline beat indexed on the largest of the four aggregate counts. Two other policies coincided on this sample. The original study met its tenth-size and accuracy targets on cases 09–10. The subsequently requested unseen stress test invalidates a general claim. Results from the separate post-hoc prose experiment are development evidence only.

[Replay instructions](README.md) · [Initial raw results](comparison.json) · [Unseen results](unseen/results.json) · [Timing and categories](profile.json) · [Per-case views](arms/)

## Post-hoc repair · keep the prose

The initial cold view contained 32 of the 120 invented work records verbatim. The missing details were often natural sentences inside noisy tool output. A second sweep tested eight retention filters without access to the question strings or keys at execution time. The optional combined filter keeps distinct prose-like lines with a source label, multiple sentences or decision language. It is intentionally conservative.

| Filter | View tokens | Complete work records visible |
|---|---:|---:|
| Frozen outline | 9,846 | 32 |
| Unindented prose | 17,902 | 120 |
| Multiple sentences | 14,655 | 120 |
| Labeled records | 14,606 | 120 |
| Rule vocabulary | 14,930 | 81 |
| High word density | 30,534 | 120 |
| Long paragraphs | 13,995 | 120 |
| Rule or long change | 15,877 | 102 |
| Combined | 17,549 | 120 |

`wjnscript view run.log.wjn --notes` selects that combined view. The test used no fetch and no answer hints. Sol got 199/200, using 22,961 all-in o200k tokens with a 33.00 s median wait. Astra got 198/200, using 22,824 with an 8.58 s median wait. Both got all ten first actions correct. The additional evaluation used an independent grading prompt on the same keys. Haiku had reached its 60-call budget. This is **post-hoc evidence**, not an independent validation of the filter. The label and sentence heuristics fit the way these jobs were recorded. A terse reversal, a number in a table, or a diagram can still be missed. Use the raw store to check critical evidence.

The original test used [the unchanged folder](../wjnfold.py) and [the original main cases](manifest.json). In the held-out test each of the 270 commands was executed locally in an isolated fixture using an installed Python 3.13.7 standard library and a fixed driver. Fictional notes were inert JSON. Each run shows an intentionally broken adapter, a failed test and focus check, a repair and successful reruns. Cases 01–03 used an off-by-one adapter. The median in case 04 was insensitive to that perturbation, so the remaining fixtures explicitly omitted one result to force a real test failure. Logs normalize local paths and preserve command ordering. Times and test execution IDs can differ on regeneration. The original captures are the authoritative test inputs.

[Retained evidence measures](unseen/prose.json) · [Unseen input files](unseen/raw/) · [Exact lookup receipts](unseen/answers/) · [Anonymous scores](unseen/grades/)
