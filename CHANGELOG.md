# Changelog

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
