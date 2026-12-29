# Records of rounds 9 and 10

Every prompt fingerprint, reply, receipt and invented job is in two packed files, [round 9](round9/records.tar.xz) (2,660 files) and [round 10](round10/records.tar.xz) (990 files). To check and open them, run this in `lab/`:

```sh
python unpack.py
```

It compares every byte with [packs.json](packs.json), then puts the files where the reports expect them. `python unpack.py --check` only compares. Links in the reports that name a single reply, a job or the word list lead here.

After that you can count everything again, without a model:

```sh
python -m unittest test_plan test_bundle test_file_local test_round10 test_batch10
python r9_verify.py
python r10_score.py score
python r10_review.py score
```

`r10_score.py` and `r10_review.py` need the counters: `pip install tiktoken==0.14.0 tokenizers==0.23.1`. The first run downloads four public word lists.

`r9_astra.py fresh` counts the replies again too, but stops at its last step unless you have the original Caveman skill file. Without it, two jobs book a reloaded instruction in another column. The totals are the same.
