# Try a batched review

No account or model is needed. From the project folder, use Python 3.10 or later. When installed, replace “python wjncli.py” with “wjnscript”.

    python wjncli.py capacity round9/dev/cases/06/v0.csv round9/dev/cases/06/v1.csv 752
    python wjncli.py bundle round9/dev/cases/06/open.json --log pending.json
    python wjncli.py bundle pending.json --section 1
    python wjncli.py bundle round9/example.json --log received.json
    python wjncli.py bundle received.json --section 1

Use new log names on a repeat run. Existing logs are never overwritten.

The first command checks the CSV change. Counting the heading, row 14 went from 50 to 54. The new total was 747 against 752. An exit of zero means the total fits, one means it exceeds the limit and two means a refused input. The elapsed microseconds will differ on each run.

The second command has the files’ measurements and both lists of alternatives. It has no witness testimony. It prints a missing-review notice. The third command shows the full section, including the open step.

The fourth command supplies K, the actual reviewer answer for this example. The last one prints “The reviewer selected Olive, Flint, Ridge and Kite in order.” K is second, first, second, first. With the private filing sheet the clerk recorded SUFT. Neither the sender nor the relay needs that sheet.

## How to supply evidence

Start with [this manifest](example.json). Each event has an arrival tick, the JSON result from the capacity command, an array of full-sentence notices and two ordered pairs of distinct record names. The table header is item,units with stable unique item names and nonnegative integer values. Use two revisions of the same ordered items. The checker rejects identical tables and row reordering.

Use a trusted producer for the manifest. The tool checks its structure and internal consistency. It cannot authenticate a manually entered measurement, decide if the witness is right, or detect withheld warnings. Keep sender and receiver on the same order and pair list. Human text, doubts, prohibitions, warnings, permissions and irreversible operations have separate [literal fields](../wjnrelay.py). Do not encode them in the choice alphabet.

There is one response per flush. In codes, null means missing. Missing trailing entries also remain open. A through D represent 11, 12, 21 and 22 on one sheet. A through P run from 1111 to 2222 in lexicographic order on two sheets. Anything else is refused. Hold for an operator on any refusal.

## Timing

The CLI replays timestamped events. The [scheduler](../wjnbundle.py) returns the due tick, review indices and immediate notice text. On a warning it yields a hold before yielding the ordinary review. Use an event loop with a five-tick timeout for live work. The offline command cannot interrupt an already running inference call or guarantee a wall-clock delivery time. The service records a hold even if a later capacity check passes. No action here publishes, approves, or launches another agent.

For a failure example, use [job one](../RECORDS.md). It prints the literal warning and places the entire job on hold. Every numbered section stays available in the saved log.

## A local filing sheet

Use this option only if the receiving service has an authoritative copy of the destination map. The inspector still supplies the private judgment. Keep the map at the receiving end.

    python wjncli.py file round9/example.json round9/filing.json --log bins.json
    python wjncli.py bundle bins.json --section 2

A stale pair list, unknown code or invalid destination stops the command. Missing answers stay missing. A hold remains visible even when the bins can be computed. The local filing replay changes who knows the map and is [scored separately](LOCAL.md).

## Planning a longer queue

    python wjncli.py plan round9/finite/events.json
    python wjncli.py plan round9/finite/events.json --multiple

Each tick is an array of the number of sheets, a warning flag and a known-register flag. This is a scheduling tool. Real warning text must still reach the operator verbatim. The first planner uses a maximum of seven two-choice sheets per token. The second accepts several separate token slots per wake and needs a known public timetable. Both print a full-price estimate with the fixed [calibration and limits](finite/PROOF.md). The seven-sheet code is checked by program. The model tests used at most two sheets at a time.
