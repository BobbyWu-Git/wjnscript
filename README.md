# WJNscript

WJNscript makes long work logs shorter before an AI reads them, so each reading costs fewer tokens. The full log stays on your disk as ordinary text. This is an open experiment: every trial is written down, the failed ones too, and you can add yours.

**Ledger kept about a tenth of the text exchange and lost too many answers.**
On [ten new fictional work logs](lab/round5/second/RESULTS.md), the target allowed two fewer correct answers per reader. Sol lost eleven on balance and Astra lost seven.

| Reader | Correct out of 200, full → Ledger | Exchange kept | Total client tokens kept | Estimated credits, full → Ledger |
|---|---:|---:|---:|---:|
| Sol | 196 → 185 | 9.84% | 40.57% | 23.57 → 5.48 |
| Astra | 199 → 192 | 9.70% | 38.74% | 118.26 → 37.25 |

The exchange counts instructions, history, questions and replies on o200k_base. The client also counts its own context. Costs depend on cache hits. Routine rows made up 92.45% of the bytes. Expect less savings on varied prose. A separate model graded answers against keys. One short Sol reply shifted later answers. [See where the evidence went.](lab/round5/second/DIAGNOSIS.md)

## All rounds so far

| Round | What we tried | Tokens | Right answers | Verdict |
|---|---|---|---|---|
| [1](lab/STRUCTURED.md) | A fixed short form for 40 similar jobs | 1,030 → 606 against terse English (41% fewer) | 400 → 400 of 400, both readers | Works only for batches of similar jobs. A single message costs more. |
| [2](lab/HANDOVERS.md) | Short messages, 9,000 spellings in many languages and symbols, shared state | 28% fewer than normal writing, 8% fewer than Caveman ultra | Sol 148, Astra 150, Haiku 141 of 150 | Plain English words won most spellings. Sending only changes saved far more than shorter words. |
| [3](lab/context3/RESULTS.md) | Folding long histories, looking up details | Sol 515,877 → 110,063, Astra 515,727 → 68,280 | Sol 196 → 172, Astra 199 → 192 of 200 | Missed. Readers didn't know what to look for. |
| [4](lab/round4/RESULTS.md) | A notes view that keeps the prose | Sol 366,064 → 283,895, Astra 365,160 → 278,987 | Sol 194 → 191, Astra 194 → 195 of 200 | Missed. Kept too much and needed a second request on every job. |
| [5a](lab/round5/RESULTS.md) | Focus: search with the question before reading | Sol 443,395 → 52,141, Astra 442,210 → 51,039 | Sol 179 → 171, Astra 194 → 171 of 200 | Missed. Lost links between records. |
| [5b](lab/round5/second/RESULTS.md) | Ledger: keep whatever breaks a repeating pattern | Sol 441,897 → 43,500, Astra 441,052 → 42,799 | Sol 196 → 185, Astra 199 → 192 of 200 | Best saving so far, still missed. Odd numbers in similar rows got lost. |

Arrows go from the full text to the short one. The rounds used different jobs, so compare within a row. [Every single trial](TRIALS.md), including the dropped ideas · [All 55 result records](RESULTS.md) · Round 6 is running.

## Try it in a minute

Use Python 3.10 or later in this folder. Reading a log runs locally with no extra packages.

```sh
python wjncli.py ledger example.log.txt
```

Ledger skips repetitive rows and marks the gaps. Look for the cracked tile and the replacement code. Compare the [original](example.log.txt) around line 154. To install the command, run `python -m pip install .` and try `wjnscript ledger example.log.txt`.

For a specific question try `python wjncli.py focus example.log.txt --task "Which tile needs a replacement?"`. To keep a [lossless archive](lab/context3/README.md), use `python wjncli.py fold example.log.txt`. Protect that archive like the original.

## When to read the original

A high reading can look like every other row. [Two logs with different answers](test_ledger.py) produced the same view. Keep the original for audits, inventories, numerical comparisons, safety checks and permissions. A missing line proves nothing.

## Join in

[Read the trials](TRIALS.md) · [Compare results](RESULTS.md) · [Test your own program](CONTRIBUTING.md)

Contributions and failed trials are welcome. Use invented data only.
For offline verification run `python -m unittest` with Node.js 22+ installed. From `lab/` run `python replay_round5b.py` to verify the latest test without a model. Archived instructions assume that folder. Some live research scripts use paid services. The [practice commands](CONTRIBUTING.md) use no default model.

## Who made it

Idea and direction: Bobby Wu. Codex wrote the program, ran the tests and wrote down the trials. Claude planned the rounds, checked the results and published them.

[MIT](LICENSE) · [Third-party notices](NOTICE)
