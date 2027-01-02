# Two signs and a number

| Direct Astra low pair | Write | Read | Both on all four counters | Right | Send errors | Nonexact readings | Both books | Whole client | Credit equivalent |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| [r24 composition](../../RECORDS.md) | 200 | 231 | [431, 431, 483, 431] | 40/40 | 0 | 0 | 1,248 | 45,346 | 4.646 |
| [r24 challenge](../../RECORDS.md) | 159 | 159 | [318, 318, 416, 318] | 40/40 | 0 | 0 | 1,248 | 45,232 | 7.081 |
| [r25 composition](../../RECORDS.md) | 200 | 231 | [431, 431, 483, 431] | 40/40 | 0 | 0 | 1,176 | 45,274 | 4.632 |
| [r25 challenge](../../RECORDS.md) | 159 | 159 | [318, 318, 416, 318] | 40/40 | 0 | 0 | 1,176 | 45,160 | 4.562 |

Each pair received the same book and none received a software expansion. The first set is the original 40-message composition exercise. The second is 40 new combinations using the same grammar, deliberately including zero, large quantities, both spelling exceptions and adjacent ordinary signs. This is a controlled stress sample, not a new natural-language benchmark. The first exercise had normal 1,807 tokens, 40/40, client 45,580 and ultra 1,473 tokens, 36/40 with four disputed paraphrases, client 46,975. The new 431 is 70.74% below ultra on those messages. At the same mix 1,176 setup tokens break even with ultra payload at 46 messages. Paying for the actual ultra prompt once instead of treating it as free changes the setup comparison. No payback is assumed across unrelated tasks.

## What the listener sees

The first packet in both versions is aa3aa. Position one selects the subject. Position two selects the action. The digits carry a literal amount. Next comes the evidence type. The last position supplies the subject’s predicate. The message is “The login bug is fixed. All 3 tests passed. I need your review before I proceed.” Each side of the decimal is one tokenizer token on every pinned counter. Their meanings come from position. Latin letters and punctuation are signs here, not English abbreviations. The verified mixed-script alternative reached 432 on these same messages.

## Which minimum did we reach?

Hold the amount fixed, with 10 subjects, 20 predicates, 20 evidence statements and 20 actions independently selectable. Every choice must be distinguished. A single nonnumeric common sign would have to distinguish 80,000 meanings. Even granting the entire 55,622 ordinary common token forms cannot suffice. Therefore at least two fixed, separately priced common symbols are required in the worst case, in addition to the decimal field. The construction below uses exactly two. The gap under this contract is zero for the raw fields. Both the native writer and native reader meet that same width.

Require a separately priced, unaltered decimal quantity from 0 through 999 without leading zeros. On o200k, cl100k and DeepSeek those digits cost one. Qwen pays one per digit. Each endpoint therefore needs 3 or, on Qwen, 2 plus the digit count. The language has 80 million field combinations over that range. The two code symbols have independent dictionaries and unique inverses. The proof uses a fixed-width symbol alphabet and a separate numeral with no contextual recoding, timing or other side channels. For actual contiguous pricing, the implementation checked all 400 symbol strings before and after all 1,000 amounts, 800,000 token boundaries for each construction on each counter. These checks are not 80 million model reads. Line separators, literal notices, aliases, escapes, checksum, setup and the additional English account cost extra.

If the number can be implicit in an opaque lookup or a shared document, this lower bound does not apply. It also makes no claim about independent human meanings, deadlines, name spelling or the minimum average for skewed traffic. The readback sample exercises 80 messages. It cannot prove future model behavior on the other combinations. The challenge traffic of 318 on o200k includes 40 × 3 plus 39 newlines at each endpoint.

## Round 24. Restrict both axes to lowercase Latin letters

There are 601 common lowercase pairs out of 676. The program considered all 230,230 choices of 20 columns. For each fixed column set, each row has a known number of missing entries. Taking the 20 smallest row costs minimizes the sum because row choices are independent. Exactly three column choices achieve the minimum of two missing cells. No unmodified 20 by 20 lowercase table has a lower cost. The selected rows abcdefhiklnoprstuvmw and columns abcdeghiklmnoprstuvy miss mh and wv. Replace them by af and aj, both unused and common. The map remains injective. Those two special cases are real instructions counted in the book.

## Round 25. Search the full common repertoire

Allow any printable two-code-point ordinary common spelling without edge whitespace or numeric characters. Start with the 3,091 eligible directed edges. A complete 20 by 20 table cannot lose a participating row or column when vertices of degree below 20 are removed. Repeated pruning leaves 1,697 edges, 57 possible row characters and 48 possible column characters. Enumerating columns in increasing order visits each set once. Intersect eligible rows on every extension. A branch with fewer than 20 remaining rows cannot recover. Sum choose(m,20) over the 183 complete column sets with m eligible rows. The count is 11,763 unordered row/column set pairs, before permutations of the labels.

An independent reverse-direction traversal started with the unpruned graph. It found 6,744 row sets admitting 20 columns and 239 admitting 21. Therefore 6,744 + 239 × 21 = 11,763. Minimizing punctuation then nonlowercase forms among full tables chooses rows abcdefhiklnoprstuv-_ and the same columns abcdeghiklmnoprstuvy. No exceptions remain. This alphabet won a comparison against all eligible scripts under the specific two-code-point contract. A multi-character factor, another tokenizer or a non-Cartesian assignment could change the outcome.

The comparison changes setup by 72 tokens for two desks, from 1,248 to 1,176. Traffic is unchanged on these two pages. The first set has two literal escapes. This advance does not fix the transfer failure of the 40 earlier free messages.

[Lowercase enumeration](../r24/rect.json) · [Complete search](exact.json) · [Reverse count](reverse.json) · [Boundary receipts](boundaries.json) · [New book](book.txt) · [Earlier free messages](../r21/RESULTS.md)
