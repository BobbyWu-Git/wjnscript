# Open messages

A sender and a receiving agent share a short premise. The sender sees the private working notes. Only the sender's new words and verbatim notices go to the receiver. The receiver writes its own full account for whoever acts next. This arrangement does not require a list of possible answers, a fixed industry schema, access to the receiver's internal state or a model running on the machine.

Every test keeps a sender-side journal. Inspect a single message three ways.

    python wjncli.py print round11/r11/archive/00.json --number 1
    python wjncli.py print round11/r11/archive/00.json --side wire --number 1
    python wjncli.py print round11/r11/archive/00.json --side received --number 1

A source lookup is local to the sender’s archive. It is not a magical decoder. A receiver asking to see that text again would be charged its entire length. The private account and the receiving agent's interpretation may disagree. The command marks failures and keeps protective text visible.

See [sources and limits](RIVALS.md), [conditional estimates](floor/FLOOR.md), [practice grid](GRID.md), [protocol](PROTOCOL.md), [later trial rules](EXTENSIONS.md), and [round 11](r11/RESULTS.md). The optical screen compared the same synthetic lighting conversation with an image of its ten messages. It increased estimated reader input from 523 to 1,331 tokens, after subtracting the matched text input and adding back the text payload. All ten number checks survived the image versus nine in text. This estimate is from paired client receipts, not a published image-token formula. The separate optical model was not run.

For local replay from the repository root with cached tokenizer dependencies, use python r11_floor.py and python r11_summary.py r11. Later rounds have their own frozen runner. This reuses receipts without making new requests. The Caveman prefix itself stays outside this repository, so the replay uses its previously verified count unless the pinned file is supplied.

## Why these ideas returned

Prior register 14 searched substitutions on thirty handovers. Here the receiver has to recover changing state in a long conversation, with no fixed domain or set of answers. Compared with 93, the guessing experiment supplies receiver context, blind continuations and two distinct targets. Compared with 125, no actual shared database is assumed. Compared with 167, a picture is measured as the reader's entire message. The practice grid tests combinations across a page. Earlier proof rows about a closed set of choices continue to apply only under those conditions.
