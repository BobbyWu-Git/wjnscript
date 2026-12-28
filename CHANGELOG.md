# Changelog

## 0.7.0

- New `wjnscript relay`, `explain`, `resolve` and `observe`: a program between two agents that passes decisions on as one digit and warnings in full. Experimental.
- Round 8 results, 20 new jobs: 4.35 tokens per handover against 33.65 for Caveman ultra and 41.35 for normal writing. Goal missed, two jobs wrong.
- With programs on both sides: 1.58 per handover, 20 of 20 right
- A proof of the lower limit for one kind of handover, and a second reading that shows what it leaves out
- The front page now shows tokens per handover. The whole jobs of round 7 moved to the Talk page.

## 0.6.0

- New `wjnscript talk`: prints a 55-token text to paste into each agent. Experimental, tuned after the test.
- New `wjnscript read`: prints an outline of a file and the lines you ask for, or the whole file with `--edit`
- Round 7 results, 20 whole jobs: Talk alone cost 2% more tokens than normal writing, 19 right. With `read` it cost 1.6% less, 20 right.
- The front page now shows whole jobs instead of single messages

## 0.5.0

- New `wjnscript audit`: keeps unusual rows, warnings and stated limits, and names what it left out
- New `wjnscript demo`, `--version` and a proper `--help`
- Round 6 results: about 86% fewer tokens. Sol 195 to 194 and Astra 198 to 193 of 200. Second set incomplete.
- The program is now a package in `src/wjnscript`. `python wjncli.py` is now `wjnscript`, or `python -m wjnscript`.
- New documentation, examples and pictures drawn from the result records

## 0.4.0

- First public version, with `ledger`, `focus` and the lossless archive
- Rounds 1 to 5, every trial and every reply
