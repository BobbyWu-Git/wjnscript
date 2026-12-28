# What crosses the channel

This is a narrow protocol for three settled binary choices at a time. It is suitable when a reviewer chooses between already named records and the next operator has their own work sheet. The receipt is human-readable. A recipient who does not have the same ordered pairs needs the full report.

## A worked example

1. The sending desk knows which of three pairs of records are current. It sees the first, second and first alternatives as correct.
2. In [the codebook](BOOK.txt), first–second–first is 2. That is the sender’s one-token report. The relay receives the code, the agreed order and the service's measurements. It logs the full selected names and any notices. Nothing about permission is encoded by 2.
3. The receiver reads the digit and any required sentences. Given local bins A/B, C/D and E/F, the corresponding private work record is ADE. The bin letters stay local. Their creation counts in whole-job output.
4. The roles reverse for the remedy review. The relay validates the chain of record IDs. A mismatched predecessor or an unknown code stops processing. Supply the complete chain again. No absence of a response is an approval.

## Commands

Use Python 3.10 or newer. No installation, inference or network is required. The examples create new files and refuse to overwrite existing logs.

```sh
python wjncli.py relay round8/example.json --log review.json
python wjncli.py explain review.json
python wjncli.py resolve round8/form.json --log work.json
python wjncli.py explain work.json
```

The first file is an ordered array of typed check and review packets. Inspect [the example](example.json) and [the parser](../wjnrelay.py). A check with no exception can advance a local queue. A failed check must carry a full warning. The script emits a routing result, never executes a received command and never releases work externally.

The [form example](form.json) exercises a different interface. When both endpoints have exact local records, the first script matches three settlement lines against an agreed grammar. The second selects three local bins. Unknown wording, unrecognized fields, duplicate JSON keys, inconsistent names, stale references and malformed choices are rejected where checked. The “signed” label is a trusted input field in this synthetic experiment. It does not authenticate anything. Use only independently validated records. Do not interpret an untrusted string as authority.

To collect a file difference, `python wjncli.py observe OLD NEW RESULT.json` returns the changed filename, the first differing line and recorded test fields. RESULT.json contains `test`, `exit`, `count` and `elapsed_ms`. A separate test runner supplies these measurements. The tool does not run or validate the underlying test. See the [collector and resolver](../wjnresolve.py).

The schema separates typed notices from record choices. Only record names belong in a pair. Use full literal sentences for warnings, prohibitions, permissions, uncertainty, irreversible actions and anything addressed to a person. Reject a new unresolved issue and resolve it in full before sending selections. Syntax checks cannot detect a missing warning or a false statement. The full log records what the relay received. It is not a transcript of a reviewer’s private reasoning. Keep the source evidence too.

## Workload and checks

The [generator](../r8_data.py) builds long orders and two evidence reports per job, with inspection observations, older contradicted records, filed corrections, two routing tables and exceptions. Each report is 300–1,500 words. This length applies to the source records. Replies are unrestricted in length. They can be much shorter. Each decision requires three current selections. An evaluator knows the target. The private relay API receives no answer key, private mapping, future event or generated source text. The source and destination services in the local-access comparison do get those records on their own sides.

Four rounds occur in order.

1. Intake is a public check with an automatic transition.
2. The inspector reads the first report and sends findings.
3. The reviewer records a private three-letter bin file and sends remedy choices based on the other report. The two outputs share one turn. For the relay the first three letters stay local and the final digit crosses. For the three prose controls the local file is the first line and the rest is the message. The inspector records a private bin file from the return handover.
4. The harness compares both files with the reference and records closure. Wrong selections and malformed relay responses fail. A scripted check cannot award itself a pass. This fourth round is a local verification and is not used to pad the number of handovers.

The development race used 12 print or packing jobs. The private arm had short inspection extracts there. The [frozen test](FREEZE.md) uses 20 new catalogue and stage-cue jobs. All four primary arms read the same long order and evidence in the relevant roles. The two new families use different documents, terms and private maps with the same three-pair structure. The work is constrained record selection. This does not establish results on unrestricted planning, novel code, open-ended reviews or unstructured human discussion.

All live turns use Sol in fresh contexts through the Codex CLI. A local controller passes only the relevant material to each role. The normal arm receives no style instruction, Be brief receives those two words, [Caveman ultra](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md) receives its complete pinned skill and invocation, and the relay receives the [book](BOOK.txt). The local-access alternative needs a reader only for a notice. In development one reader interpreted “write a local receipt” as a file operation. We kept that failure. The confirmation uses an explicit single-sentence acknowledgement. Local work stays on hold whenever there is a notice.

## Payment boundaries

The top metric counts only model-written transmission plus model-read transmission, excluding instructions for every arm. A mixed turn is charged the token count of the complete output less the token count of its private three-letter file. This charges the prose delimiter and any other transmission syntax. The receiver pays for the complete message as an independent token sequence, including exact guard sentences. The saved turns also record the incremental change when adding the message to the receiver prompt. These can differ with surrounding text. The [finite checker](../r8_verify.py) verifies every real digit boundary in the fixed-width private output and guard payload. The main proof is about the explicitly segmented message interface.

All ordinary orders, task instructions, private source reads, styles, local artifact writes and replies count toward the full exchange. CLI totals include the client’s context, cached input and generated output. Only the visible transmission is part of the channel theorem. The machine can store, format and transfer bytes without model-token cost. That still takes computing time and storage.

The local comparison fixes two decision opportunities per job even when no model is called. It gives the scripts more knowledge. Its number of actual deliveries, calls, and average per delivered notice are shown separately. In both settings mandatory literal notices are an additional application rule. If all decisions and all safety handling stayed in conventional software without any required model delivery, the model-token minimum would trivially be zero.

## Verification

Use `python -B -S replay_round8.py dev` or `python -B -S replay_round8.py new` for offline replay. Both verify generated fixtures, prompts, receipts, logs and scores using the saved counter values. For independent counts use `--count` with the [benchmark dependencies](../BENCHMARK.md) and a local copy of the pinned upstream skill at `scratch/SKILL.md`. Its digest is checked. Run `python r8_verify.py dev new` to check symbolic cases and guard boundaries and `python r8_variants.py new` for the local setting. The [independent critique](review/draft.json) preceded the [revised proof](../PROOF.md). An additional cross-family review is outside this experiment.
