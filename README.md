# WJNscript

WJNscript makes long work logs shorter before an AI reads them, so each reading costs fewer tokens. The full log stays on your disk as ordinary text. This is an open experiment: every trial is written down, the failed ones too, and you can add yours.

**Ledger kept about a tenth of the text exchange and lost too many answers.**
On [ten new fictional work logs](lab/round5/second/RESULTS.md), the target allowed two fewer correct answers per reader. Sol lost eleven on balance and Astra lost seven.

| Reader | Correct out of 200, full → Ledger | Exchange kept | Total client tokens kept | Estimated credits, full → Ledger |
|---|---:|---:|---:|---:|
| Sol | 196 → 185 | 9.84% | 40.57% | 23.57 → 5.48 |
| Astra | 199 → 192 | 9.70% | 38.74% | 118.26 → 37.25 |

The exchange counts instructions, history, questions and replies on o200k_base. The client also counts its own context. Costs depend on cache hits. Routine rows made up 92.45% of the bytes. Expect less savings on varied prose. A separate model graded answers against keys. One short Sol reply shifted later answers. [See where the evidence went.](lab/round5/second/DIAGNOSIS.md)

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

Round 6 is running. Contributions and failed trials are welcome. Use invented data only.
For offline verification run `python -m unittest` with Node.js 22+ installed. From `lab/` run `python replay_round5b.py` to verify the latest test without a model. Archived instructions assume that folder. Some live research scripts use paid services. The [practice commands](CONTRIBUTING.md) use no default model.

Bobby Wu · [MIT](LICENSE) · [Third-party notices](NOTICE)
