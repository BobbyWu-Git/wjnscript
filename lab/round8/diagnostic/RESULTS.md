# Separating a hold from a selection

The two [failed private jobs](../FAILURES.md) returned prose about a known test failure where the relay expected a digit. We added a single paragraph to the [codebook](BOOK.txt). It tells the reviewer the service already records and delivers existing warnings, that labeling a record is for diagnosis only, and that a genuinely new concern still stops the link. The service journals the literal notices before calling the model.

These were fresh Sol calls on the **same 20 jobs**, with new receipts. The original result stands. The rerun is evidence about a specific failure, not another held-out test.

| Measure | Frozen private | Clarified private | Zero-error minimum |
|---|---:|---:|---:|
| Written | 87 | 40 | 40 |
| Read | 87 | 103 | 103 |
| Total / 40 required handovers | 4.350 | 3.575 | 3.575 |
| Ratio to minimum | 1.217 | 1.000 | 1 |
| Completed jobs | 18 | 20 | — |
| Model calls | 57 | 60 | — |
| Book per agent | 207 | 309 | — |
| Visible exchange | 62,495 | 70,717 | — |
| Total CLI tokens | 1,363,908 | 1,440,839 | — |
| Estimated credits | 11.708 | 9.173 | — |

The clarified path used one written and one read token per decision, plus 63 literal notice tokens. The same counts held on o200k_base, cl100k_base, Qwen and DeepSeek. All 40 messages reached a reader. The receiving prompt’s measured token increase equaled the payload total on every counter. There were no questions or retries for a better answer. Per-run credits reflect actual cache hits. A lower estimate with more tokens is possible.

Two copies of the clarified book cost 618 tokens. At the observed savings, retention pays back after 17 handovers versus normal and 22 versus Be brief. The Caveman ultra setup cost is already larger. This excludes role instructions and assumes both agents remember the codebook. The actual model calls each included it, for 18,540 instruction tokens.

Run `python -B -S r8_diagnostic.py` from the project root to verify saved receipts. [Counts](result.json) · [Full service notices](service) · [Turns](runs) · [Formal scope](../../PROOF.md)
