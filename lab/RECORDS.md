# Records of rounds 9 to 37

The prompts' fingerprints, replies, receipts and invented jobs are in packed files. **From round 11 on, the folder names and the round numbers differ:**

| Round | Folder | Files in the pack |
|---|---|---:|
| 9 | [round9](round9/records.tar.xz) | 2,660 |
| 10 | [round10](round10/records.tar.xz) | 990 |
| 11 to 26 | [round11](round11/records.tar.xz) | 1,108 |
| 27 to 30 | [round12](round12/records.tar.xz) | 760 |
| 31 | [round13](round13/records.tar.xz) | 38 |
| 32 | [round14](round14/records.tar.xz) | 25 |
| 33 | [round15](round15/records.tar.xz) | 2 |
| 34 | round16, nothing packed | 0 |
| 35 | [round17](round17/records.tar.xz) | 23 |
| 36 | [round18](round18/README.md), nothing packed | 0 |
| 37 | [round19](round19/README.md), nothing packed | 0 |

To check and open them, run this in `lab/`:

```sh
python unpack.py
```

It compares every byte with [packs.json](packs.json), then puts the files where the reports expect them. `python unpack.py --check` only compares. Links in the reports that name a single reply, a job or the word list lead here.

After that you can count everything again, without a model. Most of it needs the counters: `pip install tiktoken==0.14.0 tokenizers==0.23.1`. The first run downloads four public word lists.

## Count rounds 36 and 37 again

Run the steps for round 35 first, up to `r34_fixture.py`. Then:

```sh
python -m unittest test_open_line
python -X utf8 r36_count.py
python -X utf8 r36_table.py
python -X utf8 r36_open.py
python -X utf8 r37_table.py
```

`r36_test.py` and `r37_test.py` hold the prompts and sent the requests. `r36_test.py check` also needs Caveman's `skills/megacave/SKILL.md`, which is theirs and not here.

## Count round 35 again

```sh
python unpack.py
python r34_fixture.py
python audit34.py
python audit35.py
python r35_test_score.py
python r35_test_table.py
```

`r34_fixture.py` builds the small invented repository with Git. `audit35.py` counts the 60 messages a second time and damages them in 9,231 ways. The last two score the saved replies.

**One number will differ.** The saved score says that our program refused 22 of 60 messages. We mended the program after the test, so your recount says 0.

One writing run ends in `.failed`. Its request was blocked once, the Codex app sent it again and got an answer. We cut the app's own log lines from the end of that file.

## Count rounds 11 to 33 again

```sh
python -m unittest test_open11 test_packed test_stream
python audit12.py
python audit13.py
python audit14.py
python audit33.py
python r33_read.py round15/messages.wjn
```

## Count rounds 9 and 10 again

```sh
python -m unittest test_plan test_bundle test_file_local test_round10 test_batch10
python r9_verify.py
python r10_score.py score
python r10_review.py score
```

`r9_astra.py fresh` counts the replies again too, but stops at its last step unless you have the original Caveman skill file. Without it, two jobs book a reloaded instruction in another column. The totals are the same. One of the five tests in `test_r32b_client.py` needs that file too.

## What is not here

- **Our own subscription meter.** The readings belong to an account. Where a report names the meter, the file is not published.
  In 554 receipts of rounds 27 to 31 we took that reading out and replaced the service's worker numbers with w001 to w095. Nothing else in them changed.
- **The script that counted how often each kind of message occurs in our own work papers** (round 34). Its result is here, as [counts only](round16/mix.json). The papers are private.
- **The programs that sent the requests in rounds 11 to 32.** `guard11.py`, `cloud11.py` and `run12.py` are stand-ins: they read saved replies and refuse new requests. The sender of round 35, `r35_test_run.py`, is here to read, but needs two of our helpers to run.
- **The hard stop figures** in the plans of rounds 36 and 37, for the same reason. The place is marked.
- **The second set of round 6.** It was stopped and has no score.
- **The Blood and Rattle texts** read in round 35. The [revision](round17/sources/blood.sha) [numbers](round17/sources/rattle.sha) are here.
