# Round 37: does the open line hold up when a model writes and reads it?

Written January 1, 2027, before the first model call. Form, rules and pass mark were set before the facts were seen; the number of passes was changed once after that, for the price.

**Question.** For a single sentence outside a shared repository, is our open line cheaper than Caveman's classical Chinese mode, and read at least as well?

**Facts.** 20, each about a different invented project. Number 1 is the React example. The other 19, and their questions, were written by a fresh helper that was told neither the purpose nor the forms.

**Forms.** Megacave, ultra and the open line. Each writer gets the same records and a rule of about the same length (68, 66 and 66 tokens). Megacave's and ultra's are our own short wordings of their rules, from rounds 35 and 36. No reader gets a legend, and each one reads exactly what the writer of the same pass wrote.

**The open line.** One of nine first words, a colon, the fact in plain words (`wjnopen.py`). Changed since round 36, before this test: nine first words instead of four, because facts are not only faults.

**Questions.** Two for each message, one about the content and one about the reason. 40 for each reader.

**Runs.** GPT-6.3 Astra, medium, Codex 0.180.0, no tools. First pass: one writer and one reader for every form, which is also the trial. Second pass: megacave and the open line again. Ultra gets one pass, for the price. 10 calls. The second pass starts only if no request is refused and no message is missing.

**Pass mark.** All of these, over both passes:
1. Fewer tokens in sum than megacave (o200k): written, writing rule once, read once.
2. Also fewer without the rules, messages alone.
3. No more wrong answers than megacave.
4. The program accepts every open line as it was written.

Under 5 % is called "no real difference", also if it passes.

**Plain English.** Said in any case: how ultra does on the same facts, and what the open line costs without its first word. If ultra is as cheap, the gain comes from short English and not from our form.

**Cap.** A hard stop was set before the first call; the figure belongs to our account and is left out here. A refused request stops its form. It is not reworded, split or sent again.
