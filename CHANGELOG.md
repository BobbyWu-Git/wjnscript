# Changelog

## 0.9.1

- New `wjnscript open`, the open line: one sentence about anything, without a shared repository, like `bug: new ref, re-render. useMemo`. The program checks the first word and that it is one line. It shortens nothing and can't check a fact. Experimental.
- Round 37, 20 facts from 20 invented projects, written and read by GPT-6.3 Astra, rules included: 2,136 tokens as open lines, 3,286 in Caveman's /megacave (classical Chinese), 2,070 in Caveman ultra. All answers right. So the saving against megacave comes from short English, and ultra does the same without us.
- Round 36, megacave on the 60 coding messages of round 35: 2,881 tokens, and 2,161 with the same help as ours. Ours needed 1,468 and ultra with that help 1,508, so there the saving comes from the program.
- Megacave won the React example of Caveman's own page: 13 tokens, and our program refused that sentence. Worded by hand, the same facts are 10 tokens as an open line, and also 10 in plain short English.

## 0.9.0

- Rounds 11 to 35. The newest ones are made for coding agents.
- Round 35, a small test on 60 coding messages: 1,468 tokens against 2,387 for Caveman ultra, 39% fewer, 720 of 720 questions right over all four ways of writing
- Ultra with the same help needed 1,508, no difference shown. So the saving comes from the program around the messages, not from our language.
- A whole run with the Codex app's own text was only about 2% shorter than with ultra
- Our program would have refused or misread 22 of the 60 messages. It accepts them now. A warning that is cut off cleanly still goes unnoticed.
- Made-up signs did very well in exercises built for them, and none of 40 ordinary messages fitted them
- Blocked and stopped tests are listed by name on the [benchmark page](docs/benchmarks.md#blocked-and-stopped-tests)
- The trial notebook now has 1,101 rows. Many are small steps of a search by program.
- The `wjnscript` command has not changed. The programs of the new rounds are in `lab/`, because they only know the invented examples they were tested on.
- Six more packed records. `python unpack.py` in `lab/` checks and opens all eight.

## 0.8.0

- Round 10 results, 20 new jobs with choices from a list: 81% fewer tokens and 57% fewer estimated credits than normal writing, 20 of 20 right against 18. Two jobs cost more credits.
- Code review, 10 new jobs: 33% fewer tokens, 44% fewer credits, all right. The goal of half was missed.
- Round 9 results: 57% fewer tokens on a weaker model, but 15 of 20 right against 19
- New `wjnscript batch`, `bundle`, `plan` and `capacity`: up to seven review sheets in one short reply, filed by a program that knows where they belong. Experimental.
- A second proof, for sheets that may wait and go together, with its conditions
- The trial notebook now has all 393 rows, sorted by how they ended
- The replies of rounds 9 and 10 are packed into two files. `python unpack.py` in `lab/` checks and opens them.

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
