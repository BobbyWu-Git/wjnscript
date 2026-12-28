# Contributing

**Never contribute real logs, private data, keys, names, account details or local paths.**
Invent every example. Check the outputs, metadata and images too. Use a public alias for attribution. Failed trials belong here.

## Measure a program

From the checkout root install the optional counter. It caches a public vocabulary on first use.

```sh
python -m pip install tiktoken==0.14.0
python bench/run.py --out scratch/size -- python wjncli.py ledger
```

Replace everything after `--` with your command. It receives one UTF-8 history filename as its last argument and writes only shortened text to stdout. Use a fresh output folder each time. Open its summary.json to compare body tokens. This step never asks a model.

For a scored run, supply your own reader. There is no default service. The example assumes you provide my_reader.py. Check your provider's costs first.

```sh
python bench/run.py --out scratch/scored --reader python my_reader.py -- python wjncli.py ledger
```

The reader gets one prompt filename per call. Read it as UTF-8, send only that text to a fresh context with tools disabled and print a JSON array of answer strings in order. Use a wrapper for extra flags. Each job runs both arms in alternating order. The driver withholds keys from prompts. Do not let either command inspect other files. The checker compares case-folded answers with whitespace normalized. Wrong lengths abort. Synonyms can fail. Keep these scores separate from historical blind judging.

Exchange counts include every prompt and raw reply. Use a single call per arm. Include extra requests, setup, retrieval, shared instructions, returned data and any model-based shortening in totals if you extend the driver. Report client overhead and cache counts separately when available. Never use a body-only count to claim a win.

## Add a result

1. Copy [one record](results/r5b-exchange-ledger-sol.json) to a new lowercase filename in results/. Replace every value. Use a submission date (YYYY-MM-DD), exact program and reader versions, suite, grading method and counter. Use scope `exchange` for the driver or `client` for totals that include wrapper overhead. Historical versions identify frozen round snapshots. Run `python bench/receipts.py` to check early reader totals. These measure reading already prepared messages. [TRIALS.md](TRIALS.md) also shows the older text-only measurements.
2. Copy the reviewed output to a new folder under lab/ and put its relative path in replies. Include prompts, replies, keys or links to existing keys, marks, settings and the command to repeat it. Set cost to null if unknown or give full, short and unit. Use the exchange and right fields from each arm in summary.json.
3. Run `python bench/results.py` to check all files, then `python bench/results.py --write` to regenerate RESULTS.md. Run `python -m unittest`. Submit a pull request with the data, record and table.

The target on each reader is **at most two fewer right out of 200 and at most 20% of full exchange tokens**. Report every counter and check whether total client tokens also fell. Public histories are practice. A claim needs new histories written after freezing the program, keys fixed before testing, independent readers and blind grading. Keep misses and the full baseline.

## Add histories or an idea

Start a new lab/ folder. Add ten fictional UTF-8 histories in histories/ and matching questions/ files such as [01.json](lab/round5/second/questions/01.json). Each array has twenty objects with q and answer strings. Include rationale and evidence, actions, joins across records, paraphrases and unanswerable questions. Document provenance and reuse rights. Pass `--suite lab/your-folder` before `--out`. Add a linked table at the top of TRIALS.md. Leave frozen rounds untouched.

For an idea, open a new idea issue with a tiny invented case, the decision at risk and a test that could disprove it.
