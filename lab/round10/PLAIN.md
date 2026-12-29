# What fits in one token, and what the whole job costs

**Astra low finished all 20 new table jobs with 81% fewer client tokens and 57% fewer estimated credits than normal writing.** A separate code-review test saved 33% of tokens and 44% of credits. It missed the half-bill goal.

## What the math proves

One review sheet asks two questions, each with two possible answers. That makes four outcomes. Seven sheets have 16,384 possible outcomes. Eight have 65,536. We [checked every vocabulary entry](../round9/finite/alphabet.json) and found 55,622 ordinary strings that each count as one token in isolation on all four counters. Seven fit. Eight cannot always fit in one such token.

That limit assumes every combination is possible even given the clerk’s own knowledge. Each combination must lead to a distinct correct filing. Only the reviewer knows the choices. Both sides agree on the order, the alternatives and the code. The service cannot see the choices in advance. No errors are allowed. Timing, silence, prior hidden information and extra message boundaries cannot carry a choice.

For [the one-token scheduling rule](../round9/finite/PROOF.md), sheets stay in order and have the same time allowance. Work takes zero clock ticks. Arrivals precede a simultaneous warning. Send when seven are ready, the oldest sheet is due, a warning arrives or the input ends. Each group needs one reviewer request and one clerk request. Each warning immediately needs a separate operator request and full text. No role can be merged or remain active for free. Known facts need no model call. With fixed positive costs per role, this rule minimizes wakes and the modeled bill. More token slots, variable prices or a service that knows the filing map change that calculation.

## What we measured

| Local Astra low | Client tokens/job | Credits/job | Requests/job | Right |
|---|---:|---:|---:|---:|
| Normal | 199,831 | 10.16 | 9.1 | 18/20 |
| Caveman ultra | 215,898 | 11.69 | 9.1 | 19/20 |
| Earlier two-sheet rule | 84,870 | 7.38 | 4.0 | 20/20 |
| New rule and local filing | 38,010 | 4.40 | 1.8 | 20/20 |

In [practice](practice/RESULTS.md), an Astra reviewer returned one correct token for seven sheets on 12 of 12 trials. A program read the answer. Teaching the table cost 25,832 tokens each time. A seven-letter reply needed only 78 tokens of instructions and averaged 3.33 reply tokens. It also got 12/12. We chose it before testing new jobs because it cost less overall.

The [new jobs](new/RESULTS.md) used 58 sheets. The service could file locally on 16 jobs. Four still required a clerk. Message traffic was 2.17% of ultra. Only two new jobs actually contained seven sheets. The [code reviews](review/RESULTS.md) each required an immediate hold and a reviewer. Removing the catalog lookup saved just one of three requests. Both methods got 10/10.

## What remains open

Neither the proof nor these small tests guarantee reliable free-form conversations, large-batch reading by another model, savings at other cache prices or safe automatic approval. A missing decision stays open. Send warnings, permissions, prohibitions, doubts, irreversible choices and text for people in ordinary sentences.

[Try a seven-sheet review](USE.md) · [Run agreement](PLAN.md) · [Trial register](../../docs/trials.md)
