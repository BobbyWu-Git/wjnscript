# Remove the gap between packets

| Astra low, independent direct read | Writer | Reader | Four counters, both | Right | Whole client | Credit equivalent | Seconds |
|---|---:|---:|---|---:|---:|---:|---:|
| [composition](../../RECORDS.md) | 161 | 201 | [362, 365, 417, 363] | 40/40 | 45,539 | 4.813 | 43.0 |
| [challenge](../../RECORDS.md) | 118 | 118 | [236, 236, 334, 246] | 40/40 | 45,412 | 4.739 | 34.8 |

The 40 combinations from R17 use 362 tokens vs ultra 1,473 and normal 1,807 on o200k. That is 75.42% below ultra and 79.97% below normal, before the book. Each method had a fresh sending and reading desk. Only the new stream was run in this round. The original two controls are unchanged. Both desks read the 684-token stream instructions. At a constant mix, 50 messages recover those 1,368 tokens compared with ultra payload alone. Including the instructions once at each desk gives 1,730 against 1,807 normal at forty messages. Model-client totals are nearly level, 45,539 vs normal 45,580. Forty-one tokens are not convincing evidence of a reliable whole-client improvement.

No observed transcription or reading error on either set. The second 40 are controlled variations, including rare combinations and numbers from zero to 999. There is no normal or ultra claim on this second set. The earlier ordinary-prose trial remains negative.

## How it works

Two characters, a decimal amount, two characters. A packet is uniquely split because a digit cannot be a role symbol. Read the first pair as action and subject, then the number, then the second pair as evidence type and predicate. Repeat immediately. A literal escape or safety sentence forces an independent line. Declared identifiers and a batch check are supported in the offline tool. Neither was charged to the original native pair because they did not use them.

The search covered 24 arrangements and 12 maximum run lengths plus 96 crosses of the best four arrangements. Selection used the original forty. The challenge source was fixed before the search and held back from selection. Full streams can use different token boundaries from separately priced signs. The challenge writer and reader each paid 118, less than the 120 for individually tokenized fields. This is possible because some adjacent two-sign endings and starts merge. It does not disprove the R25 bound under separate pricing.

## Try the actual files

    python -B wjncli.py book --stream
    python -B wjncli.py pack round11/r26/composition/source.txt --stream
    python -B wjncli.py unpack round11/r26/composition/checked.wjn
    python -B wjncli.py verify round11/r26/composition/checked.wjn round11/r26/composition/source.txt

The complete checked practice stream costs 206 tokens to read. The second checked file costs 123. The program reproduced the transmitted signs for both pages, then verified exact bytes. Added headers cost five tokens on each page. The CLI instruction text costs 655 per desk and describes the later checked protocol, separate from the frozen trial. The short check detects accidental changes imperfectly. Verification against a full English reply compares exact text.

[288 arrangements](../../RECORDS.md) · [96 crosses](cross.json) · [Winning book](book.txt) · [Checked stream](../../RECORDS.md) · [Original reading](../../RECORDS.md) · [Scope of the earlier proof](../r25/RESULTS.md)
