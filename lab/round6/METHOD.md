# What the value audit checks

The input is ordinary UTF-8 text. The program never writes to it. It splits the log into command outputs, records likely protected lines, compares measurements and chooses which rows to retain. It leaves source line numbers beside every retained span. A command’s gap notice covers the unprinted lines inside that command. Subtract the printed ranges to locate those lines.

## Which values get another look?

The filter recognizes recurring layouts by replacing numbers and single-letter codes with placeholders. A small group inside a larger run can still contain many rows of one layout. Its frequency in that particular output matters. The selector keeps unusual groups, identifiers linked to shorter records and breaks in otherwise increasing long serials. Long narrative output competes for optional space according to the words in the supplied task. The optional budget uses a rough local token estimate, independent of the four later measurement counters. This keeps the command usable offline. Protected or distinct rows can exceed the target.

Named scalar assignments are compared across the document with matching limits. A unit without a clear field name uses a proximity band of 5% or 0.01 in that unit, whichever is larger. Sign changes use the measurement label and subject when available. The scanner also recognizes changes to a keyed value for a repeated subject. It errs on the side of printing more when a threshold has a named field. This is a set of text patterns, with no universal understanding of units, references or rules. Ambiguous names, conversions, numbers in prose, ranges, dates and labels spanning multiple lines can be misinterpreted.

## Two checks with different costs

The normal command probes individual occurrences of words, numbers, recognized times, dates and states. Names use word fragments and mixed IDs can have several parts. The first pass fixes the selection and represents the view as a sequence of references to source lines. For each occurrence the program edits the line in memory, replays that copy operation, checks for a change and reverts the edit. Other spans cannot change under this fixed projection. If the change was invisible, the program adds the original occurrence to its command’s notice. The total named count must equal the number of hidden occurrences. Numbers and times are compared within kind, words and states alphabetically. Numbers from different columns can share a range. A number’s row association cannot be reconstructed from that range. Non-alphanumeric symbols are outside this check.

The slower [full rebuild](../r6_verify.py) refits the entire selector for each one-at-a-time edit. On [the example](../example.log.txt), 662 of 809 edits changed the view, 147 left it unchanged with a notice, and zero went unreported. The fixed projection named 745 hidden occurrences. Many hidden edits would change the selection or the range if the program refit the selector, so the two counts answer different questions. Run the slow check on small files only.

## Requesting a missing value

The test harness accepts an exact “not in this view” response at a numbered position. It looks up only the flagged questions, with no answer key or supporting indices. It ranks source lines by stemmed question terms, expands through less common terms from the leading results and retrieves up to 16 hidden candidates plus four supporting hits per question. All flagged questions share one new request to the same model. Its response can only fill those positions. Ordinary “unknown” responses stay as given. There is no second retry. Reader time and token accounting include this new request in full.

The terminal program runs without any model. The numbered reader and follow-up logic belong to the benchmark. The original file remains the source of truth.
