# WJNscript · a kill test for short agent handoffs

**Question.** Can a fixed mathematical record beat a careful human's short English when the reader has to recover the facts?

## Where this fits

| Precedent | What it does and the gap for this test |
|---|---|
| [CRISP, NeurIPS 2026](https://www.amazon.science/publications/crisp-compressed-reasoning-and-inter-agent-symbolic-protocol-for-efficient-multi-agent-llm-communication) | Symbols and compressed logic for debate. Closest idea. A debate win does not establish faithful recovery of each field in a handoff. |
| [CLSR](https://arxiv.org/abs/2606.29354) | Evolves symbolic protocols and routes reasoning by query. We want one representation that two independent readers can implement without a router. |
| [G2CP](https://arxiv.org/abs/2602.13370) | Communicates operations and fragments over a shared knowledge graph. Our receiver starts with no external graph. |
| [ELPAC](https://arxiv.org/abs/2612.39676) | Optimizes readable protocols for sender, receiver and decoding costs. We fix the rules by hand and charge for teaching them. |
| [TOON](https://github.com/toon-format/spec) and [Notation Matters](https://arxiv.org/abs/2605.29676) | Compact data serialization, then empirical tests of reading and producing tool calls. Shorter encodings can lose accuracy. We test handoff recall against terse English. |
| [FIPA ACL](https://www.doc.ic.ac.uk/~alessio/teaching/03/fipa-specs2.0.pdf) and [KQML](https://userpages.cs.umbc.edu/finin/talks/aa01tutorial.pdf) | Give messages communicative roles while allowing separate content languages. We fix the content as well. |
| [Lojban](https://www.lojban.org/static/publications/level0/lojbanLevel0.pdf) | Gives human language an unambiguous parse. That alone neither chooses one spelling per record nor minimizes tokenizer cost. |

**Contribution to test.** No claim to invent symbolic communication. Try a self-contained tuple of goal, finite facts, bounds, state, result, evidence, unknown and request, with local names. Canonicality would cover equality of typed records, never equivalence of arbitrary propositions. The useful output may be a negative benchmark.

## Decision rule fixed before measurement

Write eight fresh cases each for five kinds of work. Freeze 40 terse notes, equivalent minified JSON, TOON, hand-written tuples and ten short factual questions per case. Compare candidate signs in context with tiktoken o200k_base and cl100k_base. Use the same ten-message batches, questions and answer instructions across formats in fresh sessions of GPT-6.2 Sol and GPT-6.3 Astra. Hide keys and other formats. Score exact answers ignoring case and outer whitespace. Missing answers count wrong.

Require **at least 30% fewer handoff tokens on both encodings** including one legend per ten messages, and **at most four fewer correct out of 400 on each model** than English. Show singleton, shared-legend payback and raw totals too. Exclude common test questions from handoff size. If it misses, allow one redesign on the same cases, reported as exploratory. Stop after a second miss. Only a pass warrants a grammar, codec, tests and release draft.
