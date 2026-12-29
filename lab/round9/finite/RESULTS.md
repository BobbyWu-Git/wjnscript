| 8,403,829,949,774,376 trace and delay combinations | Batches | Wakes incl. operator | Decision tokens | Fixed-price whole tokens |
|---|---:|---:|---:|---:|
| Original, two sheets | 72,207,728,588,056,488 | 202,860,274,554,089,364 | 144,415,457,176,112,976 | 4,687,676,767,571,265,648,864 |
| Revised, seven sheets | 57,176,813,313,691,504 | 172,798,444,005,359,396 | 114,353,626,627,383,008 | 3,990,091,989,687,986,741,424 |
| Exact one-slot minimum | 57,176,813,313,691,504 | 172,798,444,005,359,396 | 114,353,626,627,383,008 | 3,990,091,989,687,986,741,424 |

**43,970,298,902,769,219,997,536** feasible one-slot dispatch plans are represented. The original rule matched the minimum on **2,055,664,679,422,576** cases and used more groups on **6,348,165,270,351,800** (75.5390%). The seven-sheet rule matched on every case, with zero aggregate gap and zero individual violations. The largest original gap was 10 batches.

All horizons 1–14, all common delays 0–5, zero to two sheets and one independent known fact toggle per tick, with and without a warning. The largest horizon has 28 sheets, 56 hidden binary choices, up to 14 known records and 14 mandatory alerts. We count each trace at each delay separately. The alert column is included in the wake and token totals at 22,868 per operator request. These are exact sums of fixed-price simulations, never subscription charges.

## By time horizon

| Ticks | Traces × delays | Legal plans | Original above optimum | Extra pairs | Revised above optimum |
|---|---:|---:|---:|---:|---:|
| 1 | 72 | 96 | 0 | 0 | 0 |
| 2 | 864 | 2,656 | 120 | 120 | 0 |
| 3 | 10,368 | 87,296 | 2,688 | 2,944 | 0 |
| 4 | 124,416 | 3,138,016 | 44,608 | 53,056 | 0 |
| 5 | 1,492,992 | 118,985,920 | 656,128 | 841,984 | 0 |
| 6 | 17,915,904 | 4,670,480,640 | 9,073,024 | 12,567,040 | 0 |
| 7 | 214,990,848 | 187,644,722,688 | 120,751,104 | 180,258,816 | 0 |
| 8 | 2,579,890,176 | 7,665,055,070,720 | 1,566,894,592 | 2,517,943,808 | 0 |
| 9 | 30,958,682,112 | 317,011,213,129,728 | 19,973,358,592 | 34,473,544,704 | 0 |
| 10 | 371,504,185,344 | 13,237,607,901,960,192 | 251,315,552,256 | 464,772,630,528 | 0 |
| 11 | 4,458,050,224,128 | 557,039,116,524,556,288 | 3,131,537,838,080 | 6,190,256,439,296 | 0 |
| 12 | 53,496,602,689,536 | 23,588,639,616,781,393,920 | 38,731,082,448,896 | 81,639,480,098,816 | 0 |
| 13 | 641,959,232,274,432 | 1,004,188,202,722,446,262,272 | 476,261,722,472,448 | 1,067,946,382,114,816 | 0 |
| 14 | 7,703,510,787,293,184 | 42,941,951,458,836,860,207,104 | 5,829,767,941,259,264 | 13,874,637,197,869,056 | 0 |

## Multiple token slots per wake

The broader transport allows 44,021,909,039,521,109,203,200 plans across the same traces. The independently verified wake count is 172,563,144,065,869,924. Its exact offline cost is **3,984,632,090,153,175,380,400** tokens. Taking every pending sheet at the earliest deadline cost more in 38,496,467,604,352 cases. The largest such penalty was 6 tokens. The planner selects the least-cost partition by induction over every feasible last group. It needs a public timetable. The streaming rule needs no such foreknowledge.

## Reproduction

From the repository root, using Java 17 and Python 3.10 or newer. Use an idle-priority shell for the long search. The Java program prints six sets of CSV rows, one per delay. The delay groups may interleave across runs. Java diagnostics go to standard error. Save standard output as ASCII or UTF-8 without a byte order mark.

    javac -d . round9/finite/Exact9.java
    java -Xmx96m -cp . Exact9 14 > round9/finite/search.csv
    python r9_verify.py
    python r9_multiple.py
    python r9_tick.py
    python r9_finite_report.py

With tokenizer dependencies and cached vocabulary files, run python r9_alphabet.py and python r9_symbols.py. The latter checks 21,844 complete round trips across one through seven sheets. The full vocabulary download is unnecessary if the cached files are present.

[Contract and proof](PROOF.md) · [Java totals](search.csv) · [Independent program](../../r9_verify.py) · [Verified counts](verification.json) · [Multiple slots](multiple.json) · [Try the planner](../USAGE.md)
