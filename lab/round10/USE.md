# Try local filing

The new command needs Python 3.10 or newer. It uses no account, model or network.

    python wjncli.py batch round10/example.json round10/private-map.json --log review10.json
    python wjncli.py bundle review10.json --section 1

The [example](example.json) is the actual response CAABBAC for seven sheets. C selects second then first, A selects first then first, B selects first then second, and D selects second then second. Keep the [destination sheet](private-map.json) on the receiving machine. This example files CUKBRHXSYNVDMQ. Use a fresh log name each time. With the package installed, replace “python wjncli.py” with “wjnscript”.

Supply a trusted ordered list of events, including each tick, the two pairs, the machine check and all literal notices. Codes are one sequence of one to seven A–D letters per dispatch. Sheets arriving at the same tick are admitted before a simultaneous alert. A batch is due at seven, five ticks after its oldest arrival, on an alert, or when the input explicitly ends. This offline command replays the recorded times. A live event loop must deliver the alerts and enforce the timeout. It cannot interrupt a model already running.

A missing response is null or a missing trailing code. It keeps the job open. A failed check or notice triggers a hold. Both return exit 1. An invalid code, mismatched sheet or malformed input returns 2. A completed local draft returns 0. The caller remains responsible for evidence quality, access and sending all protective text. No command here releases or publishes work.

## Reproduction

With the same [four tokenizer dependencies](../counters.py) and cached data, run from the repository root.

    python r10_score.py score
    python r10_review.py score
    python r10_report.py new review
    python -m unittest test_round10 test_batch10

No new model calls are made by these commands. The repair tests execute preset local arithmetic and string/list operations in isolated Python processes. Model replies select catalog entries only. No reply is executed as code. The Caveman style length and digest are retained. If the original [pinned skill](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md) is available in scratch/SKILL.md its joined prompts can also be verified.

The main comparison uses 14 jobs with two sheets, two jobs each with three, five and seven. Every sheet has a timed table change, a prose report and two private choices. Each role gets a fresh conversation per job, with a new thread on a book-width change. The continuation receipt includes its preceding turns. Subtract them once. One clerk event in the ultra arm of job 11 included an unexpected CLI item. Its completed response and exact cumulative usage were recovered from that synthetic role's own local log and its prompt digest was checked. No answer was requested twice. The recovered timer uses the interval between submission and the recorded completion.

The 20 main jobs use the [selection](selection.json) fixed by [practice](PRACTICE.md). The [separate transfer test](review/PLAN.md) uses a single sheet of two code findings and the established one-letter code. The code review does not require a long batch. The base and selected expressions are recorded in the fixtures. Every original test and each candidate combination can be checked independently of a model.
