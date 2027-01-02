# WJNscript R33 · local counting and plain reading

The selected text totals 3,276 tokens against 3,694 for ultra across the 124 messages written from facts. The book adds 182. This missed the 25% gate. No model was queried for this experiment.

## Read it

Run the following from the private project root using standard Python.

```text
python -X utf8 -B r33_read.py round15/messages.wjn
```

[All messages with plain readings](ALL.md) · [Book](BOOK.md) · [Plain reader](../r33_read.py) · [Only reader inputs](messages.wjn)

The .wjn file is a local JSON container. Each job holds its original shared record and ordered pairs of turn number and transmitted line. The book text is stored once. Transport accounting uses the line text plus separators and two copies of the book. Job numbers, JSON syntax and the human inspection copy are local storage. Each end knows the job and chronological turn count. Existing job records are common setup. A reader that needs the full inspection copy as model input would pay for that separately.

Part handles reset per job. A single letter with a number uses the default measurement, such as L12 for a left slip at 12 seconds. A dot joins possession. A capitalized common word includes the article “the”. Other sentences start in lower case. Keep names in the record unchanged. The lower-case name z is defined at most once per job. A caret reuses only the first statement of an earlier turn in the job. Put any new qualifier after it. Protected sentences go after a literal bar and stay in full. Start a line with a bar to keep the entire message literal. Code in backticks remains unchanged.

## Rebuild and audit

Use the project Python environment with the existing local counters and scratch utilities on its import path. Run `r33_build.py` and then `audit33.py`. The audit also exercises the reader from incomplete histories. No CLI model launch is needed. The standalone reader has no dependency on the experiment scripts or tokenizers.

- [Input labels](nouns.txt) and [classification rules](../r33_counts.py) classify original ultra wording. The nouns are manually chosen domain names. Event matches are conservative. Other content includes verbs and values. This estimates distribution, not independent semantic information.
- [Token ledger](../RECORDS.md) has token IDs, visible spans and labels. [Audit](audit.json) reports both endpoint counts. The first number of each residual is fixed-token subtraction. The second is a fresh tokenization after deleting the spans, retaining residual spaces. These destructive diagnostics do not imply a valid sentence.
- [Authored clauses](clauses.txt) provide one input per from-facts turn, in round order. Warnings come from the original keys. The reader does not access these sources. Earlier draft controls use the original reference sentences. [Pairs](../RECORDS.md) keeps the reference, ultra text, encoded line and expansion for human inspection.
- [Search](search.json) contains the measured combinations. Score is message cost plus the instructions paid at both ends. The search checks all structural subsets, then greedy one-rule changes from two starting prefix sets. New names are chosen greedily on the full conversation and declared on first use. This gives the encoder hindsight. No global optimum or blind meaning score is claimed.
- Opening and closing readings (not published) are rounded shared subscription percentages. Model tests and paid calls were both zero.
