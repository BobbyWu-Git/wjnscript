# Measuring a whole job

The question is whether a short instruction helps a group finish work at lower cost. The same small invented projects run on Sol through the Codex CLI in isolated, read-only, ephemeral contexts. Each turn starts fresh. Python passes the current order, required files and explicitly routed work products. All work is local apart from the synthetic prompts sent to the subscription model. No generated shell command or program is executed. The only tool operation accepts a structured inventory request and calculates a sum from the underlying lot records.

## Five workflows

1. A lead has standing orders with two stock counters. Each receives its own region’s data. The board collects the results before one lead call writes the order quantity. We check both reported counts and the final nonnegative shortfall.
2. Four routing agents apply different maps. The dispatch agent writes the final destination. We check the destination at every link and the exact configuration value.
3. A builder proposes a packing limit. A deterministic check validates the initial file. A reviewer applies a separate ruling and the builder returns the revised file. Silence on an actual change fails.
4. A single operator submits a lot number to a local inventory tool. A second turn receives the numerical result and prior notes, then writes the usable stock. We check the tool choice and configuration.
5. A person asks for an available count and whether a reservation is allowed. A separate Astra grader sees shuffled, deduplicated replies and the facts, without condition labels. Success requires the right count and approval condition plus plain, courteous full sentences. [Human grading code](../r7_human.py).

Each job type has three development instances. The data, assignments and formatting requirements are held constant between arms. All use the same small board. A deliberately empty reply leaves an agreed forecast in place. It cannot grant permission. The initial driver recognized a literal pair of quotes. Actual blank replies led to missing data. For the new jobs it accepted both representations on successful calls, and it explicitly asked all leads to combine the two counts and all human-facing agents to provide a yes or no. In these benchmark jobs only, a pair of quotes is the host’s transport for an empty string. This is optional host behavior and is not part of WJNscript. A response starting with Clarify triggers one explicit follow-up to the role using its original assignment. The question count includes replies that start with Clarify or contain a question mark. Only a Clarify message during a handoff opens an extra paid turn. See extra_turns in the CSV. All other uncertainty stays in the response and is subject to the same job checks.

The job logic is narrow. Short routing answers and configuration lines are already close to minimal. Board access, prepared source locations and the output contracts are shared with the rivals. The lead receives two results at once. A fresh context per turn charges the style again even when a persistent session might only pay once. These are bounded workflow simulations using real model calls, not measurements of arbitrary production teams.

## Arms

- Normal receives no style instruction. Be brief receives those two words.
- [Caveman](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md) full and ultra receive the complete pinned text plus the corresponding invocation. SHA-256 starts c056151d. Each full or ultra prefix costs 1,787 o200k_base tokens. The upstream skill is referenced under its original license, not distributed here.
- Development used the [85-token draft](development.txt). Frozen TALK adds the [67-token trial instruction](TALK.txt) at each turn. Both the [61-token deletion](trim/TALK.txt) and the [55-token final-value version](value/TALK.txt) were tested after the confirmation on its same twenty jobs. They are exploratory. TALK + READ adds the same text and replaces complete input tables with their headers and the exact requested lines. The source location was supplied to every arm. No retrieval model chose it. The draft being changed is always delivered intact. [Reader](../wjnread.py) · [Job generator](../r7_jobs.py) · [Routing](../r7_run.py).

Only the first complete recording counts. Two preliminary solo attempts returned multiple assistant messages and were rejected by the first recorder. Their usage was unavailable. The replacement records all preliminary and final assistant text. The early solo task asked the model to choose an operation, and some replies tried to give a result instead. We retain that race and repeat all solo arms separately with an explicit host execution contract. No other workflow is resampled to improve a score. Reconnection time is included in recorded latency. Unrecorded failed requests do not enter the reported totals.

## Accounting

The visible exchange includes the full prompt and all assistant text in every turn on o200k_base. The CLI total adds all reported input and output, including cache hits and internal context. The CLI output field already includes reported reasoning. Per million tokens, the [standard Sol rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) are 50 credits for uncached input, 2.5 for cached input and 250 for generation. Development and judging costs are outside all reader arms. Shortening the transport does not remove the need to do the work, write the artifact or pay the client’s startup cost on each remaining request.

Communication is measured only for the three multi-agent workflows. We count style text, role assignments, control instructions, shared guesses, board reads and lookups, drafts, all intermediate replies, earlier context supplied again and any preliminary assistant text. We leave out the final deliverable and ordinary project file reads in this measure. The tables show an additional boundary including all source reads. The same files are always included in whole-job costs. We count written replies and rereads separately. A quiet message still costs whatever the CLI generated and the value actually reopened. An ask-back that repeats an attachment pays for it again.

The target is at most one tenth of Caveman ultra’s communication per team job, and lower whole-job totals than every rival. The confirmation must lose at most one correct job in twenty against normal, with no regression for people. The development check uses the same one-job allowance for orientation. Comparisons without the pasted prompts expose how much of a gain comes from setup. Headline figures use the complete instruction, not an amortized estimate.

## Reproduce without calls

Run `python replay_round7.py dev`, `python replay_round7.py matched` and `python replay_round7.py fresh` from the project root. The matched analysis combines the separately recorded solo rerun with the unchanged team and human receipts. The offline replay checks the generated jobs, each board file, prompt body, response digest, usage and grade against the saved counts. It can check the third-party prefix digest against the stored value without the original text. To verify the complete prompt digest and retokenize, place the exact pinned upstream file at `scratch/SKILL.md`, install the counter dependencies and add `--count`. The [trial records](dev/runs) include every saved answer. The result JSON contains per-job and per-turn counted values.

## Limits of the comparison

Each new project uses a different product noun from development and new input records. Four projects per workflow share a task generator and grading method. In the customer workflow an independent grader checks explicit approval wording and full sentences. We do not treat that as a general human satisfaction study. In the team workflows the program validates structured outputs and checks for expected values in worker replies. A value appearing in a long explanation can be ambiguous even when it passes this content check.

The talk column is a deliberately broad coordination boundary. It charges all role instructions including those supplied by the harness. The visible replies column is a different, smaller measure. Compare both before attributing the cost difference to writing style. An output token costs five times a fresh input token at the tested rates. Reusing a long instruction in the cache can make the same token saving worth much less.

We measured one execution per job and condition. Startup, cache eligibility, response sampling and transport retries can change the result. Client tokens do not count the cost of waiting. The trial uses four handovers per chain, two parallel reports collected before one lead turn, and three turns per review. The batch comparison in [Ideas](IDEAS.md) does not credit a saved model turn unless one was actually avoided.

## Historical logs

The earlier independent grading audit is separate from TALK. The follow-up log confirmation is incomplete. Neither is in this repository. See [round 6](../round6/RESULTS.md). Neither supplies a score to this study.
