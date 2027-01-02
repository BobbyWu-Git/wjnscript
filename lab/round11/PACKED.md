# Try WJNscript P1

A short packet can describe an event, its evidence and the next action. The two desks use the same small dictionary. Each position has its own meaning. The 70 entries combine into 80,000 patterns before choosing a quantity. Keep the book version with the packet. A different book can assign different meanings to the same signs.

## Read one packet

The first measured packet in the short book is `ود3+s`. Its logical order is easier to check one character at a time, especially in terminals that display Arabic from right to left.

| Position | Sign | Meaning |
|---|---|---|
| Follow-up | و | I need your review before I proceed. |
| State | د | is fixed. |
| Number | 3 | Three |
| Evidence | + | All N tests passed. |
| Subject | s | The login bug |

The listener produced “The login bug is fixed. All 3 tests passed. I need your review before I proceed.” [See the actual independent listener and the other messages](../RECORDS.md).

## Run it offline

From this folder's parent with Python 3.10 or newer, run these commands. The sample is a UTF-8 file with a batch check on the first line.

    python -B wjncli.py book
    python -B wjncli.py unpack round11/r21/sample.wjn
    python -B wjncli.py verify round11/r21/sample.wjn round11/r21/sample.txt
    python -B wjncli.py pack round11/r21/sample.txt

The installed command is `wjnscript`. No model, account or tokenizer download is needed for these four commands. Each command reads files and writes standard output. Use a binary-safe pipe to preserve the exact bytes. Some shells re-encode text on redirection. For a new file you can use the Python interface directly.

```python
from pathlib import Path
from wjnpacket import encode, decode, check

source = Path("messages.txt").read_bytes().decode("utf8")
packet = encode(source)
with Path("messages.wjn").open("xb") as stream:
    stream.write(packet.encode("utf8"))
assert decode(packet) == source
```

`verify` compares a saved English receipt with the complete decoded record, including whitespace. It will reject a harmless paraphrase. Use this strict mode only when the two desks agree on exact rendering. A three-digit check on the full rendering catches many accidental changes, but collisions are possible. It cannot authenticate a sender. If a packet is rejected, request the original. Never treat a missing line as consent.

A repeated identifier of at least 16 and at most 192 ASCII identifier characters in the subject position can be named once with ` @A=... `. Names are local to each checked batch. Unknown lines receive a literal escape `~`. A full trailing sentence, warning, prohibition, uncertainty or permission stays attached in ordinary text. No approval is inferred. All material must be UTF-8. The current codec matches the exact phrasing in the book. It cannot infer whether arbitrary prose means the same thing.

## What was measured

Two independent Astra low desks exchanged forty purpose-built messages. One wrote the signals, the other read them without an English expansion. The best small multilingual book used **432 tokens across writing and reading**. Ultra used 1,473. Normal used 1,807. The book added 588 per desk when learned once. Counting all client traffic, including both prompts and the long receipt, gave 45,295 versus 45,580 normal. Its credit equivalent was higher. The two free messages stayed literal. The five-token batch check and the offline naming extension came later. They were tested separately.

**On forty earlier ordinary messages, none fit this exact book.** The fallback would consume 3,865 tokens against 3,105 for ultra. Only use the short form where the two desks already communicate in recurring patterns. The earlier controls and the generated composition check cannot establish a general saving.

[Packed forms](r17/RESULTS.md) · [Digits](r18/RESULTS.md) · [Sound and order](r19/RESULTS.md) · [Repairs and language origins](r20/RESULTS.md) · [Transfer and checks](r21/RESULTS.md)
