# Choosing a view before the new test

The same ten known histories from round four went through five new views. Each row counts the view alone on o200k_base, then gives the number of correct free responses by Sol. These are development scores. The independent test uses the whole exchange.

| Input | View tokens | Sol /200 |
|---|---:|---:|
| Full history | 357,505 | 194 |
| Most recent lines | 37,814 | 68 |
| BM25 | 36,164 | 145 |
| [Caveman ultra](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md) | 7,334 | 169 |
| Plain model summary | 17,266 | 192 |
| Focus | 26,667 | 196 |

The ordinary summary came within two answers of full reading and used 35% less reading space than Focus. Ultra was smallest. Their rows exclude the call that first read the whole job to produce the summary. Fresh Astra sessions wrote both from the full histories without the questions. The summary target was 1,700 tokens per job. Ultra used the upstream skill and its ultra setting. The tail takes the last complete lines within 10.5% of source bytes. Plain BM25 ranks lines with the combined question words at that same byte limit, without stemming or neighbours. Only retrieval methods get the questions at selection time.

We reused the full reader responses and collected new Sol replies for the other arms. One blind Astra grading pass per job covered all six arms. Two replies returned 19 answers, on BM25 case 6 and ultra case 10. Positions were scored as returned with an empty last slot. Missing a middle answer can shift later grades. Run `python r5_compare.py` to verify this table.

## What the local alternatives keep

Each cell shows view tokens followed by the percentage of reference vocabulary still present. The denominator counts distinct stemmed answer terms in the source per question, excluding terms already in the question. It rewards long views and misses paraphrases. **This is a diagnostic, not accuracy.** The selection code never sees the keys. Recalculate with `python r5_dev.py` using the benchmark dependencies.

| Variant | Earlier literal questions | Earlier free responses | Fourth round |
|---|---:|---:|---:|
| full | 518,147 · 100.0% | 510,371 · 100.0% | 357,505 · 100.0% |
| tail | 54,446 · 48.7% | 61,133 · 29.4% | 37,814 · 25.2% |
| bm25 | 46,562 · 78.5% | 29,471 · 91.1% | 36,164 · 90.5% |
| summary | 7,520 · 73.9% | — | 17,266 · 90.4% |
| ultra | 13,204 · 90.0% | — | 7,334 · 74.7% |
| edges | 64,058 · 78.9% | 40,457 · 88.3% | 34,987 · 96.8% |
| query | 59,685 · 85.4% | 34,485 · 90.7% | 23,948 · 92.1% |
| expand | 62,652 · 90.8% | 42,152 · 94.3% | 26,585 · 95.8% |
| state | 64,031 · 72.8% | 38,230 · 93.8% | 30,089 · 74.8% |
| arrival | 63,979 · 89.3% | 41,040 · 89.2% | 34,618 · 98.4% |
| shape | 77,811 · 90.4% | 50,797 · 96.0% | 26,161 · 97.7% |
| combined | 77,554 · 90.4% | 52,768 · 96.4% | 26,433 · 98.1% |
| focus | 78,067 · 90.4% | 52,328 · 95.5% | 26,667 · 98.1% |

Edges keeps the first and last four rows of each command. Query uses the three highest BM25 hits per question after simple stemming and adds adjacent lines. Expand follows rare words in those hits into other records locally. State promotes the last observed assignment per key and lines suggesting revisions or constraints. Arrival processes each output independently as it arrives, preserving previous chunks. Shape masks variable numbers and IDs to find exceptions to common rows. Combined uses state, short outputs and shape. Focus adds query and expansion. Guard matches have priority in every design. Focus limits ordinary evidence by bytes and retains short commands as a unit when they fit. The budget can overflow for protected lines.

Shape alone was competitive. On the second set the combination without search retained more answer words. On the fourth set, isolating outputs kept slightly more terms at higher cost. We chose Focus to keep exceptions and allow direct questions about individual rows, without a second request. The tests support the value of keeping small, varied outputs. They do not establish an independent accuracy gain from each component. The older free-response set has no stored summary or ultra control, so those entries are blank.
