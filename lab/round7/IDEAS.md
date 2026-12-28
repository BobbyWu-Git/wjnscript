# Choosing what to say

WJNscript is a short instruction for ordinary language. It needs no dictionary. The sender should be able to read every line aloud and recover the same commitments. When a person is involved, keep the message in plain full sentences.

## Which wording helped?

Ten fresh Codex calls looked at a generic coordination problem through the lenses of coding theory, poker, diagnosis, simultaneous interpreting, opening books, DNA compression, precedent, stage improvisation, search and teaching. Their [independent proposals](ideas) included combining related questions, reusing an acceptance test, settling an issue until a condition reopens it and preparing both branches in advance.

We tried ten instructions on three separate short inputs. Each isolated Sol call got one of these jobs. Report the winning name, supply a replacement setting or leave a note for a private next step. The required name, number or action appeared in all 30 outputs. The check only tests those anchors. This is a screen, not a whole-job result.

| Technique | Instruction tokens | Three outputs | Observation |
|---|---:|---:|---|
| Only changes | 50 | 29 | Removed extra score details but repeated a completed check. |
| Point to evidence | 51 | 53 | A reference can take longer than the answer itself. |
| Requested shape | 54 | 16 | Returned the name and configuration value directly. |
| Fixed openings | 57 | 27 | Some openings added a word without changing the decision. |
| Reuse shared names | 46 | 12 | Good for a replacement value. |
| Short work notes | 54 | 11 | Left just the next operation. |
| Ready-to-use fragment | 50 | 11 | Matched the shortest outputs with a smaller prompt. |
| State the alternative branch | 49 | 93 | Added speculative contingencies to simple answers. |
| Phrase it as an acceptance test | 51 | 73 | Restated the task as a check. |
| Add a reopening condition | 49 | 47 | Repeated conditions on settled questions. |

[Screen code](../r7_screen.py) · [Outputs](screen). The chosen instruction combines the short answers, reuse of shared state and direct next actions. An 85-token instruction is expensive for a single simple turn. A communication method should earn its cost over a session.

## Which transport helped?

The following isolates changes to the handling of the same correctly computed values for the nine development team jobs. Numbers use the actual generated fixtures, without additional model calls. One change is tested at a time. This is a mechanical comparison, separate from observed agent behavior.

| Delivery | Words per message | Messages per job | Board lookups | Total transfer tokens | Difference from direct |
|---|---:|---:|---:|---:|---:|
| Direct | 3.13 | 2.67 | 0 | 208 | — |
| Board and handle | 2.00 | 2.67 | 24 | 268 | +60 |
| Silence on routine review | 3.05 | 2.44 | 0 | 188 | −20 |
| Guess, then correct | 3.15 | 2.22 | 0 | 268 | +60 |
| Agree a check | 3.05 | 2.44 | 0 | 218 | +10 |
| Wake once for two workers | 3.57 | 2.33 | 0 | 214 | +6 |

Direct delivery writes and reads each short labeled value. Board delivery also writes the value and charges its lookup. Silence applies only to a verified unchanged draft. The prediction condition charges the expectation and suppresses correct forecasts. The agreed check charges its test description. Batching joins the two independent stock results with a newline. Fewer notifications can cost more text. This transport calculation gives no credit for a hypothetical avoided client turn. Only observed calls count toward whole-job results.

On short values, a handle can cost more than the value. Use it for substantial evidence the other side can retrieve. Batch independent results before waking a person or agent. A failed check, an absent reply and an approval are three different things. Silence cannot establish permission.

[Calculation](../r7_transport.py) · [Transport counts](dev/transport.json) · [Whole-job method](METHOD.md)
