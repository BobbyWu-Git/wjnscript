# How far should the filter go?

These are development comparisons. [First held-out test](RESULTS.md) · [Final held-out test](second/RESULTS.md). The first filter was already frozen when the wider comparison was requested. We kept it fixed, evaluated additional ideas on old cases, then locked the exception ledger before commissioning the second set. No result below is a fresh-test claim.

## Eight independent selectors

Each additional candidate uses a different rule to choose what to keep. All give priority to the same protected lines, which can push them above their target. Columns show o200k_base body tokens over each set of ten old histories. Sol answered the 200 fourth-round questions on each output. The same full replies and Focus replies were judged alongside them, with shuffled answer order and hidden labels.

| Rule | R3 | R3 free | R4 | Sol /200 | What helped or failed |
|---|---:|---:|---:|---:|---|
| Shortest complete commands first | 76,237 | 53,614 | 25,045 | 183 | Many decisions fit in small transactions. One long table can lose all its evidence. |
| Grammatical sentences | 52,953 | 30,020 | 42,092 | 102 | Historical prose consumes the budget while terse measurements disappear. |
| Two hops along shared names | 51,470 | 25,599 | 19,153 | 125 | Entity links reach related records but rules without names are hard to recover. |
| Median deviations by column | 93,579 | 75,395 | 21,003 | 136 | Extreme values stand out. Ordinary values that determine a threshold are easy to lose. |
| Changes between command versions | 82,905 | 55,448 | 24,726 | 190 | Strongest of these eight. Updates keep revisions visible, but unique large commands may still be dropped. |
| Marginal DEFLATE cost | 96,109 | 64,872 | 46,876 | 181 | Rare text survives, including irrelevant high-entropy records. Highest cost on R4. |
| Greedy cover of query words and pairs | 51,218 | 24,321 | 18,120 | 96 | Cheapest on R4. Covering every term fails to supply complete premises. |
| Subtract recurring layouts | 113,926 | 106,549 | 25,782 | 182 | Keeps unique rows. It can still hide an unusual number inside a common layout. |
| Frozen Focus | 78,067 | 52,328 | 26,667 | 195 | Good on known jobs, yet joins failed on new jobs. |
| Full | 518,147 | 510,371 | 357,505 | 194 | Control. |

The first [comparison](DEVELOPMENT.md) gave the same Focus replies 196 rather than 195. Grading noise alone is material at a two-answer threshold. Run `python r5_wide_scores.py` and, with measurement dependencies, `python r5_wide.py`. The [exact figures](race/metrics.json) also record a vocabulary diagnostic. Missing responses count as wrong in their original positions.

## Five other ways to give evidence to a reader

Two old jobs, tea tasting and cabinetmaking, supplied 40 decisions. Sol read the evidence. The table adds CLI input and output across both jobs, including overhead. Credit equivalents include measured cached input at [standard rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business). A setup call can be amortized across readers. A search call must be paid on each reading.

| Method | Right /40 | One-time tokens | Per reading | One-time credits | Per reading credits |
|---|---:|---:|---:|---:|---:|
| Reconstruction and two repairs | 37 | 328,342 | 50,819 | 9.135 | 0.591 |
| Rendered pages plus names and numbers | 39 | 0 | 58,651 | 0 | 0.972 |
| Same names and numbers without pages | 35 | 0 | 49,515 | 0 | 0.539 |
| Contents, lookup program, then answer | 38 | 0 | 98,281 | 0 | 1.453 |
| Ten contemporaneous notes and brief | 22 | 0 | 48,398 | 0 | 0.439 |
| Predict questions, give sourced answers | 39 | 117,786 | 50,360 | 4.372 | 0.555 |
| Packed evidence as text | 38 | 0 | 51,184 | 0 | 0.589 |

- The reconstruction experiment gave a fresh reader the outline and guarded lines, then asked another call to compare the reconstruction against the original and return the missing lines. Two cycles cost more than the resulting view.
- Four grayscale [pages](pilots/evidence-1-0.png) carried the same packed evidence as the text control. Both image and no-image arms had identical textual inputs. Codex reported 29,420 versus 24,345 input tokens on one job and 28,334 versus 24,154 on the other. The pages added 9,255 input tokens. That rules out a saving here. Rendering is local. The pilot needs Pillow to regenerate pages.
- A short contents list let the reader write a single JSON program of command numbers or literal lookups. A local interpreter executed only these two operations. The second prompt included the results, guards and questions. The extra request nearly doubled the cost against the text control. This reported cache behavior is specific to separate requests.
- The source-note trial used the first ten nonempty observations written alongside the job, plus the brief and protected lines. It tests an approximation. The original writer was never instructed to maintain a dedicated ten-line state.
- Answering predicted questions once was competitive on accuracy. The setup read the whole history first. The cheap local text arm required no setup.

See [pilot code](../r5_pilots.py) and [receipts](pilots). The five experiments informed selection. They do not establish general effects.

## Ten outside proposals

[Independent replies](ideas) came from ten separate prompts without the repository, histories, answers or previous scores. Coding theory proposed semantic parity, poker proposed possible-world preservation, diagnosis proposed ruling out alternatives, interpreting proposed deferred decisions and chess proposed merging equivalent positions. DNA compression suggested joint premise selection, court precedent proposed removing unnecessary statements, improvisation proposed cumulative deletion, search proposed causal paths and teaching proposed contrastive examples. Several ideas converge on the need to know what changes a decision.

We picked three different operations that could be falsified without assuming a general language parser. The [controlled fixture](../r5_outsiders.py) has 20 decisions, distant prerequisites, a quantity comparison, unknown stamps, repeated evidence, a warning and a permission. A fresh Sol call per view got 20/20 for all three.

| Principle | Evidence tokens | Why it did or did not transfer |
|---|---:|---|
| Chess transpositions | 13,390 | Merging equivalent fact orders alone leaves unrelated jobs. It missed the size goal. |
| Court necessity | 325 | Cumulative deletion preserves the target fact map. It requires a correct map first. |
| Teaching by contrast | 239 | Keeping the shortest witnesses against competing decisions was smallest. Enumerating all alternatives only works with a supplied decision rule here. |

The original fixture was 26,655 tokens. We also doubled part of the traffic to check a 40,005-token case with exactly the same resulting prompts. This is a controlled-language experiment. It demonstrates why irrelevant repetition can be cheap and why a program cannot assume which premises matter in unrestricted prose.

## Final candidate

The ledger makes the conservative choice suggested by these probes. It keeps every distinct statement outside dense runs of recurring layouts. No top-k limit can displace a unique line. An extra exception scan and the protected-line rule override omissions. It does not claim to infer logical equivalence. On the three development sets the view used 116,605, 113,684 and 43,800 tokens. It retained 261/261, 518/528 and 821/833 answer vocabulary terms. Those are diagnostic counts only. The [second test](second/RESULTS.md) decides on accuracy.

There is no general mathematical floor here. If two different histories produce the same view and require different decisions, a deterministic reader cannot be correct on both without more information. That proves a limit for that view. It says nothing about a different encoding. For example the ledger can hide a single reading of 99 among readings of 3 when only the number changes. See the [regression test](../test_ledger.py).
