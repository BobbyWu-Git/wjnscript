# WJNscript

WJNscript makes long work logs shorter before an AI reads them. It keeps unusual rows and marks gaps with line numbers. You keep the full file as ordinary text. The tool runs locally with Python alone.

**About 90% fewer exchange tokens, with too many lost answers.** On ten new fictional histories, both readers used less than a tenth of the full exchange on o200k_base. The target allowed two fewer correct answers per reader. Sol lost 11 on balance and Astra lost 7.

| Reader | Right out of 200, full → Ledger | Exchange kept | Total CLI tokens kept | Estimated credits, full → Ledger |
|---|---:|---:|---:|---:|
| Sol | 196 → 185 | 9.84% | 40.57% | 23.57 → 5.48 |
| Astra | 199 → 192 | 9.70% | 38.74% | 118.26 → 37.25 |

![Tokens used compared with reading the original, plus correct decisions](round5/second/reading.svg)

The exchange includes the instructions, log, questions and answers. The CLI adds its own context. Credits use [standard Codex rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) and the cache hits the client reported. Your savings depend on how much of a log repeats and how much is already cached.

## Try it in a minute

From this folder, with Python 3.10 or newer, run

```sh
python wjncli.py ledger example.log.txt
```

The [sample log](example.log.txt) has 159 lines. Ledger skips 149 routine checks. It keeps the cracked tile, the replacement code and the studio’s limits on printing the proof. Open the original at line 154 to check.

To install the command, run `python -m pip install .` and try `wjnscript ledger example.log.txt`. Replace the file with your own UTF-8 log. For question-driven search, try `wjnscript focus example.log.txt --task "Which tile needs a replacement?"`.

If you also want a lossless archive, use fresh output names.

```sh
python wjncli.py fold example.log.txt
python wjncli.py unfold example.log.txt.wjn -o restored.txt
```

The archive contains everything, even text omitted from the view. Protect it like the original.

## When to keep the full text

Ledger looks for runs of rows with the same layout. A failure message among 1,000 passing checks is easy to spot. A single temperature of 99 among readings of 3 can disappear because only a number changed. [Two logs with different answers produced exactly the same view](test_ledger.py). Keep the full text for numerical audits, exact inventories and decisions that depend on every row.

The tool scans for warnings, prohibitions, permissions and open approvals before dropping lines. All [40 test sentences](test_focus.py) survived, including when repeated. The scan uses mostly English phrases and can miss unfamiliar wording. **Verify permissions, safety and missing evidence in the original.** Short logs and varied prose may shrink very little.

## What failed and how we measured

[Eight more approaches and three outside ideas](round5/RACE.md) helped explain the tradeoffs. The [earlier notes view](round4/RESULTS.md) needed a second request on every job and raised total CLI tokens by 21–25%. [Focus](round5/RESULTS.md) did its searches before the first request. It kept about 12% of the exchange, but both readers lost answers that needed separate records. Ledger instead keeps the lines outside repetitive runs even when that exceeds its target.

After [comparing the alternatives](round5/RACE.md), we [froze Ledger](round5/second/FREEZE.md). Ten independent writers without access to the project invented ten new jobs. They supplied current and historical reports with particular records inside them. A script expanded routine rows to 92.45% of the bytes. That makes these histories far more repetitive than many conversations. The two tests use different jobs, so their scores cannot isolate the effect of changing the filter.

Sol and Astra each answered 200 free questions per version in separate sessions. Each request contained one history and 20 questions about actions, combined evidence, paraphrases and missing facts. There were no follow-up requests. A separate model graded shuffled answers against prewritten keys without seeing the reader or version. Sol returned 19 answers on one job, shifting later grades. Astra answered all 200. Both missed decisions that depended on omitted measurements.

[Results, per-job losses and timing](round5/second/RESULTS.md) · [Recorded replies](round5/second/answers) · [Test cases](round5/second/histories)

Run `python replay_round5b.py` to verify the last test offline. Add `--count` with the [measurement dependencies](BENCHMARK.md) to count tokens again. Run `python -m unittest test_focus test_ledger` for the safety examples and command tests.

### Earlier experiments

[Writing shorter handovers](HANDOVERS.md) saved 27.76% against ordinary writing and 7.76% against [Caveman ultra](https://github.com/JuliusBrussee/caveman). Sharing state saved 88.11% of new input compared with sending it all again. [Retrieval](context3/RESULTS.md) and [structured jobs](STRUCTURED.md) were separate tests.

Built by Bobby Wu with AI assistance. [MIT license](LICENSE).
