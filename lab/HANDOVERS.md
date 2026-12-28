# WJNscript

Across 30 handovers, WJNscript used **27.76% fewer tokens than ordinary agent writing** and **7.76% fewer than Caveman ultra** on o200k_base. It missed the 20% Caveman target. In ten simulated sessions, sending changes cut new input by **88.11%** compared with resending the entire English state. With the same compact channel on both sides, the wording saved 4.71%.

## Try it on a long run

```sh
python wjnscript.py fold run.log
python wjnscript.py view run.log.wjn --notes
python wjnscript.py find run.log.wjn "failed"
python wjnscript.py fetch run.log.wjn "@3:1-5"
python wjnscript.py unfold run.log.wjn -o restored.log
```

Fold and unfold use no model or network. All **20 histories restored byte for byte**. Use the short view to navigate repeated test output, big tables, file listings and revisions. Keep short human instructions visible.

**A reader can still miss a fact.** With literal search hints, the first ten histories went from 518,147 to 14,323 tokens including local lookups. Sol, Astra and Haiku scored 200, 200 and 199 out of 200. On ten new command histories with free responses and no search hints, all three lost more than the allowed two answers. They also took longer. A later prose filter recovered most of those answers in a development test.

Run `python replay_context.py` for the evidence. [What broke, timings and per-kind costs](context3/RESULTS.md) · [Store and retrieval instructions](context3/README.md) · [Whole-run cost calculator](context_cost.py). Use the calculator to include follow-up requests. A new model turn for every lookup can wipe out the saving.

## Messages and shared state

The message format needs **no legend**. For a continuing session each peer learns the 23-token update rule once (o200k_base) and keeps a local copy of the state. A bad parent check requests a fresh snapshot.

| Messages | Normal writing¹ | Short English | Caveman ultra | WJNscript | WJNscript per message |
|---:|---:|---:|---:|---:|---:|
| 1 | 199 | 187 | 168 | 168 | 168 |
| 3 | 638 | 571 | 508 | 493 | 164.3 |
| 10 | 2,117 | 1,887 | 1,719 | 1,571 | 157.1 |
| 100 | 21,960 | 18,201 | 17,259 | 15,908 | 159.1 |

¹ o200k_base message tokens, in source order. Normal means the rounded mean of Sol, Astra and Haiku writing the same jobs without a brevity instruction. The 100-message row cycles the 30 cases. These are independent messages with no shared state.

## Replay the saved experiment

```sh
python replay_general.py
```

Python 3.10+, offline, no credentials or packages. Rebuilds prompts and keys, checks message digests, scores the saved replies, verifies the omission experiment, and applies 300 updates. Token counts come from saved measurements. Add `--count` with the [measurement dependencies](BENCHMARK.md) to retokenize all 76 sets.

## What the readers could do

30 fictional handovers across ten kinds of work. Each reader chose the next move, a forbidden move, a prerequisite, an unresolved issue and a conclusion requiring arithmetic. The final text used **27.76% fewer tokens than the average normal rewrite** and **7.76% fewer than Caveman ultra** on o200k_base. The 20% goal was missed on all four counters.

| Writing style | o200k | cl100k | Qwen | DeepSeek | Sol /150 | Astra /150 | Haiku /150 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal Sol | 6,357 | 6,399 | 6,774 | 6,501 | — | — | — |
| Normal Astra | 6,009 | 6,038 | 6,439 | 6,146 | — | — | — |
| Normal Haiku | 7,477 | 7,522 | 7,901 | 7,576 | — | — | — |
| Telegraphic English | 5,438 | 5,484 | 5,771 | 5,588 | 147 | 150 | 145 |
| Caveman ultra | 5,180 | 5,225 | 5,615 | 5,311 | 150 | 150 | 139 |
| Caveman wenyan-ultra | 6,661 | 9,270 | 6,446 | 5,942 | 150 | 150 | 142 |
| JSON | 9,935 | 9,969 | 10,252 | 10,759 | 150 | 150 | 150 |
| TOON | 8,177 | 8,217 | 8,530 | 8,436 | 149 | 150 | 143 |
| WJNscript final | 4,778 | 4,816 | 5,204 | 4,928 | 148 | 150 | 141 |

The writing samples on the first three rows were measured for size only. Sol inserted two invisible characters in one answer. Keeping the locked scoring rule gives 148. Ignoring those characters gives 150. Haiku got four fewer answers right than with telegraphic English. **No claim of equal reliability.** A small multiple-choice test cannot establish that every fact survived. Some rewrites made implied actions explicit, including the shelter reservation in case 06.

[All measured forms](general/TABLE.md) · [One case side by side](general/comparison.html) · [Raw replies](general/answers/) · [Procedure and limits](BENCHMARK.md)

## What is worth shortening?

Of 9,000 candidate spellings for 500 meanings, 398 initial selections fit one token on every tested counter and in the sampled contexts. All three readers recognized 331 of those in a forced-choice test without a legend. English supplied 236 of the 331. Abbreviations and code words often worked for verbs and states. Substituting punctuation proved risky. Three readers agreed on only 10 of 40 selected punctuation signs. A few non-English words worked for phrases. Numbers and names are safest left intact.

| Use | Tested | One token and recognized by all | Best recognized alternatives to English |
|---|---:|---:|---|
| names | 16 | 13 | Short 3, Math 1, Spanish 1, Code 1 |
| numbers | 15 | 12 | none |
| other nouns | 192 | 122 | Short 17, Code 13, Punctuation 4, Math 2 |
| phrases | 66 | 19 | Code 5, Chinese 3, Spanish 2, Punctuation 2, Short 2, Latin 2, German 1, Kanji 1, Math 1 |
| relations | 42 | 39 | Punctuation 2, Latin 1, Spanish 1, Code 1, Short 1 |
| small words | 41 | 38 | Code 2, Short 1 |
| states | 59 | 41 | Short 6, Code 5 |
| verbs | 69 | 47 | Short 6, Code 5, Punctuation 2, German 1 |

[Every candidate, with context and counts](general/measurements.csv) · [Recognition by reader](general/understanding.csv) · [Tuning per counter](general/tuning.json)

## A protocol for shared work

The sender and receiver retain a set of cases, indexed by stable references. A change names its parent. An empty slot update removes a reference, a new definition adds a body, and reassignment changes a slot. Keep the sequence of instructions inside each body. Store two distinct observations separately even if they report the same value.

| Ten runs of 30 turns, o200k | New input read by both peers |
|---|---:|
| Full English at every turn | 1,114,180 |
| English with indexed changes, first implementation | 140,764 |
| English with compact changes | 139,075 |
| Caveman ultra with compact changes | 136,505 |
| Final text with compact changes | **132,530** |
| Final text with one lost state per run | 177,164 |
| Both peers receive compact changes from the start | 99,909 |

The last row changes what the producer receives. It is a separate scenario. The matched run passed the half-size target and missed the one-tenth target. These numbers count newly read text, including instructions and sender observations. They exclude reprocessing a model's entire prompt history, output costs and any provider cache discount.

## Use the codec

```sh
python wjnscript.py check --form message handover.wjn
python wjnscript.py decode --form message handover.wjn
python wjnscript.py encode --form message handover.json
python -m unittest test_wjnscript test_protocol
```

The standard-library codec is also installable as `wjnscript`. Message mode carries one ordered text body per line. The optional mathematical mode represents sets of relations, implications, sources, uncertainty and order. The channel has an exact wire encoding for typed state. The codec does **not** automatically rewrite arbitrary prose. The benchmark tests a writing method and a transport separately. [Wire rules](SPEC.md) · [Channel implementation](channel.py)

### Structured jobs

The earlier [40-job experiment](STRUCTURED.md) is available separately with `python reproduce.py`. Its 41.17% result applies to a repeated count-and-cap layout and shared legend.

### Credit

Caveman baselines use JuliusBrussee’s [original skill at the last six-level revision](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md), under [Apache 2.0](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/LICENSE). Its source is fetched separately for live comparison. Built with AI agents directed by Bobby Wu. [MIT license](LICENSE).
