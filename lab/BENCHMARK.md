# Reproduction and interpretation

## Local replay

Run everything from the project root. Use Python 3.10+ and Node.js 22+ for the independent JavaScript checks. The offline replay reads the frozen corpus, validates digests and saved answers, and reconstructs 300 peer states. The second command replays structured jobs.

```sh
python replay_general.py
python reproduce.py
```

For fresh measurements in a disposable virtual environment, install the pinned dependencies. `counters.py` downloads only the tokenizer JSON files at pinned official revisions of [Qwen2.5](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28) and [DeepSeek-V3](https://huggingface.co/deepseek-ai/DeepSeek-V3/tree/e815299b0bcbac849fa540c768ef21845365c9eb) and checks their SHA-256 digests. tiktoken fetches the two standard vocabularies. No automatic model download.

```sh
python -m pip install -r requirements.txt
npm ci --ignore-scripts --no-audit --no-fund
python replay_general.py --count
python reproduce.py --count
python -m unittest test_protocol test_wjnscript
python sessions.py
python compact_session.py english ultra final
```

`general/results.json` contains all counters, the cost when teaching the legend six times, split sizes, digests and reader scores. Files are LF-normalized. The 30 rows have one LF between adjacent messages. Costs can differ by a token from sums over separate rows. The final wire has no teaching text. The compact channel instruction costs 23, 23, 23 and 24 tokens per peer in the four listed encodings.

## Data and controls

Thirty new scenarios from [fictional sketches](general/seeds.txt), five per file. Source text and three-option keys were frozen before language work. The independent compressor saw no questions. In [the quiz](acting.py), a seeded permutation hides the first authored option. Questions test actions, bans, prerequisites, unknowns and a derived quantity. A correct ban or calculation earns two points and every other correct answer earns one. In the final text the weighted scores were 207/210, 210/210 and 196/210 respectively. Ultra scored 210, 210 and 194. Even ignoring formatting, the 20% size gate failed. Haiku missed five bans in the final form. Uncertainty about an action is reason to consult the source.

Each scored arm used six five-case prompts per model. The same quiz was given to GPT-6.2 Sol, GPT-6.3 Astra and Claude Haiku 5.5. There were 60 Haiku invocations including 48 action batches, ten recognition batches and two writing batches. No resampling for a better score. Claude totals include input, cache creation and cache reads reported by the CLI. These include wrapper and question costs, so they are unsuitable for assigning per-symbol costs. Claude reported 36,492 for the final six prompts and 37,412 for ultra. The wenyan run reported 35,670, lower than ultra on that measure. The four standalone counters all preferred ultra. The two invisible characters in one Sol reply displaced its final two answers under positional scoring.

The three normal writing samples came from separate no-quiz contexts, two batches of 15 per writer. They provide a size comparison only. All source notes were synthetic and already fairly concise. These are not measurements of everyday production traffic.

For the Caveman controls, fresh Astra contexts received the exact upstream skill and an explicit language choice. Repeating live inference requires the linked upstream file in `scratch/SKILL.md` with its pinned digest. The upstream source is not bundled. A fresh trial can differ. Keep frozen replies separate. `synthesize.py`, `annotate.py`, `ordinary.py`, `acting.py live` and `recognition.py` with model arguments invoke external subscriptions. They are optional and consume quota. The public offline commands do not call them. Normal text and competitor outputs are preserved as written, including occasional deductions such as an explicit departure time or choice of shelter. Treat the action scores as performance on those actual messages, not a controlled estimate of the effect of syntax alone.

## Search log

- The first 20 cases were the comparison segment and the last 10 a check segment. The same cases were reused in descriptive analysis and later audit. They are not a sealed external test. Some candidate choice used whole-line token lengths on each message. No final answer key was supplied to the compressors.
- First sweep covered ASCII, Chinese, clause-wise minimax mixing, grouping, transposition, single-word aliases, phrase aliases and ordered slots. The best pair was slots and grouping. The raw English clause bodies alone consumed 5,542 o200k tokens even with all role signs removed. Alias and phrase variants found no payable declaration and tied.
- An exploratory free rewrite from the original source achieved 4,095 o200k tokens in the event variant but missed the DeepSeek threshold and lost a numerical decision on Sol. That search is listed under r2 and is excluded from the Ultra-only comparison.
- Starting over from ultra, eight independent approaches tried omission of redundancy, equations, English contractions, multilingual substitutions, removal of implied wording, adjacent word packing, same-entity grouping and shorter prerequisite clauses. In table order these are rUslots, rUentity, rUmath, rUlocal, rUpoly, rUplain, rUevent and rUdecision. cut0–7 fall back to the original line on a changed numeric multiset or no strict worst-counter gain. The practice leaders by maximum counter were cut1 and cut3. The combined line choice front reached 4,665 o200k. Sol and Astra each got 150/150. A fresh review nevertheless found a misleading timing trigger, an omitted latch, a missing-evidence inference and a tentative claim made to sound confirmed. Four cases were restored.
- The [numeric search grids](general/verified-grids.json) compare eight objectives including total, maximum, relative cost, Pareto improvements and per-maker tuning. Each proposal was checked by local enumeration. The final passes varied unit and punctuation boundaries and tried compatible combinations. Several families fell back to identical strings. The last two gains were 4,731 to 4,726 and 4,726 to 4,725 o200k. Each was below 3%. Two more safety reviews restored the engineering scope and the sound timing warning. That left the blind finalist at 4,778. No extrapolation to a global optimum. Check cases cost 1,616 o200k out of the total.
- Additional search on whole lines began from [500 vocabulary targets](general/candidates.json), with 18 candidates each. The 34 core terms, top-300 source words and frequent phrases are corpus-specific. A target can have multiple candidate scripts but a selected spelling cannot denote two targets. The table measures 36-character neighborhoods on both sides at up to eight sites. Missing core terms used synthetic frames. Worst is the largest mean increment among four encodings. One-token status additionally requires no sampled increment or isolated count above one. Isolated glyphs can give wrong predictions. For example, 404 of 500 simplified Chinese candidates averaged at least two incremental tokens on their worst counter, as did 384 emoji candidates.
- The recognition test mixed three possible meanings and an unknown option. This is a screen, not a semantic guarantee. English can be trivially recognized in an English choice list. Sol returned 49 and 52 positions in two batches. The fixed comparison kept positions, counted missing answers wrong and ignored extra positions. The agreement count is 424/500, with 331 also passing the one-token filter. [Whole-line joint search](joint.py) found just 13 o200k tokens of potential gain on English before manual semantic checks. Maker-specific tuning there produced identical totals. A mnemonic like cycle for tide is unsafe and is not an approved substitution.
- [Ultra search coverage](general/ultra-search.csv) enumerates single words and repeated spans of two to five alphabetic words. Of 1,692 spans, 529 matched a map key. A total of 6,055 distinct candidate substitutions were tried in position. Unmapped spans were retained. Under a strict global one-spelling, all-occurrences and meaning filter, only one substitution saved anything on the local worst counter and none on o200k. The effective reductions came from rewriting clauses. No automatic compression rule is claimed for unfamiliar jobs.

## Counterfactuals

Every period-delimited statement in ultra was removed once. Each affected job was re-read against its five decisions. The reader also saw one intact control for each job, shuffled across 45 batches of separate jobs. Other jobs are independent, so their 145 answers were held fixed. [Raw decisions](general/drop-replies.json) and [per-statement differences](general/drops.json) preserve every outcome. The cloud readers used resting subscription contexts and were asked to mark an underdetermined choice D. Reuse can cause carryover. Different responses can reflect sampling as well as omitted evidence.

The control scored 149/150. Removing 71 of 507 statements changed at least one choice. Removing 68 lost at least one previously correct answer. Losses by probe were 19 next actions, 3 bans, 17 prerequisites, 4 unknowns and 33 calculations, or 112 weighted points across all interventions. Keep prohibitions, threshold directions, prerequisites and quantities explicit. The instruction against mixing poles is one example. Do not remove all individually insensitive statements together. They can be mutually redundant, preserve provenance or answer an unasked question.

## Ten contexts

Each [seeded dispatch board](sessions.py) starts with 19 simultaneous fictional work orders drawn from the 30, including their rules, findings, history and state. Initial English boards are 3,383–3,494 o200k tokens. These ten overlapping synthetic contexts use roster churn, not ten independently observed long projects. A 30-turn session includes initial transfer and 29 additions, removals or replacements. The sender reads the initial English board, then each English observation. The receiver reads the transmitted frames. Both pay the legend once. This is a new-input cost model for peers that retain state. Losing a state incurs FULL plus the snapshot and is tested once at turn 16. Across 300 turns English sender reads alone total 81,961. The strongest matched result therefore cannot claim the advantage of compact upstream input.

On o200k, the ASCII indexed form cost 155,031. Changing the bodies to Chinese raised it to 175,578. Mixing gave 154,893. Expanded role words cost 153,223. Name declarations cost 155,151. Exact set deduplication on the repeated-rules fixture changed 165,265 to 155,031. ASCII full snapshots cost 1,367,427, changed slots 190,181 and immutable reused records 155,031. These paired interventions interact and cannot be added as independent percentage gains. See [raw session measurements](general/sessions.json) and [compact protocol](general/channel.json).

## A model-dependent information estimate

An existing local GPT-OSS 20B MXFP4 model scored the concatenated 5,180-token ultra sample offline using [llama.cpp b13743](https://github.com/ggml-org/llama.cpp/blob/b13743/tools/perplexity/perplexity.cpp). Twenty 256-token chunks contribute 127 conditional predictions each, 2,540 positions. The first backend failed and is excluded. The completed CUDA run gave perplexity 672.8976 ± 47.52186, or log2(672.8976) = 9.394 bits per sampled token. [Recorded output](general/probability.txt).

Extrapolating to all positions gives about 48,662 bits. An ideal shared-model code using a 200,000-symbol alphabet would need about 2,764 tokens at log2(200000) bits per symbol. This is a conditional coding estimate for that particular text. It ignores decoder cost, cold starts and model mismatch. It cannot prove the minimum length of a human-readable message preserving the decisions. A 4,144-token representation is compatible with that estimate. The experiment did not find a verified one.

To repeat with an existing compatible local model, write the 30 ultra messages joined with LF and no terminal newline to a file. Use `llama-perplexity --offline -m MODEL -f FILE -c 256 -b 256 -ub 128 -ngl 17 -t 4 --ppl-output-type 1`. Verify the final estimate and all 20 chunks. Exit status alone did not identify the failed backend.
