# WJNscript 0.1 · wire specification

## Meaning

Let N be the set of names, I the integers from 0 through 999999999 and V the disjoint union of N and I. A message is an ordered tuple (G,F,L,S,R,E,Q,A) of **finite sets** of atoms. Each atom is (u,p,o,v) in N × N × {=, !=, <=, >=} × V. Ordered comparisons require integer v. Each message uses at most 26 distinct names across all its atoms. G and A must be nonempty.

| Set | Reading of its members |
|---|---|
| G | desired conditions |
| F | asserted facts |
| L | required bounds or restrictions |
| S | current conditions |
| R | reported outcomes |
| E | evidence references or observations |
| Q | open propositions, with no asserted truth |
| A | requested conditions or actions |

A job supplies a partial interpretation D from N × N to V. Evaluate the atom as D(u,p) o v. Undefined lookups and ordering a name give unknown. Equality compares like types by exact value, different types compare unequal. Inequality negates equality, preserving unknown. Within each role except Q the atoms are a conjunction (false if any false, true if all true, otherwise unknown). Each member of Q is queried independently. The role stays attached, so asking for a condition never asserts it. An evidence name is a reference supplied by the sender. A receiver must check its provenance separately. No evaluation authorizes executing anything.

Record equality means componentwise set equality of the typed atoms. Duplicate members and input order do not matter. Case, role, operator and name spelling do matter. This preserves claims, including conflicting ones. Inferring that two different claims imply each other, translating synonyms and deciding what a symbol refers to are outside the codec.

## Syntax

One ASCII record. SP is byte 32, LF is byte 10. Every literal space below is exactly one SP. There is no BOM or terminal newline. Braces indicate repetition, square brackets optionality, and adjacent productions concatenate.

```ebnf
wire    = short | long
short   = word " " word " " word nat " " word nat " " word nat " " word " " word " " word
long    = "@ " name {" " name} LF line {LF line}
line    = tag " " atom {" " atom}
tag     = "G" | "F" | "L" | "S" | "R" | "E" | "Q" | "A"
atom    = ref " " ref op value
op      = "=" | "!=" | "<=" | ">="
value   = ref | nat
ref     = "a" ... "z"
nat     = "0" | nonzero {digit}
word    = letter {letter}
name    = letter {letter | digit | "_" | "-"}
```

Letters are A–Z and a–z. Digits are 0–9, nonzero excludes 0. Names and words are at most 64 bytes, naturals at most nine digits. The following constraints are part of the syntax.

### Long form

Declare exactly the distinct names used, in ascending byte order. Their indices 0 to 25 correspond to a through z. References must be defined. Print nonempty role sets once each in GFLSREQA order. Print each distinct encoded atom exactly once in ascending byte order per role. All references are local to this record. No external table is needed.

```text
@ Bay boats crew dock move tide
G b e=a
F b d=3
L b d<=6
Q b f!=0
A c e=b
```

Here a denotes Bay and b denotes boats. The goal is move(boats) = Bay. The reported dock value for boats is 3 with a ceiling of 6. Whether tide(boats) differs from zero is open. The request is move(crew) = boats, whose operational reading belongs to the job.

### Mandatory short form for count handoffs

```text
pack mugs Rome40 box8 paused24 log lids recount
```

Read the pattern as `g x siteT unitC stateD proof topic next`, with T,C,D decimal and all eight words distinct. T and C must be positive, and 0 ≤ D ≤ T. The exact expansion below is also the recognition rule for the encoder. Quoted names are literal. Every set is a singleton.

| Role | Atom |
|---|---|
| G | (x, g, =, site) |
| F | (x, "target", =, T) |
| L | (x, unit, <=, C) |
| S | (x, "state", =, state) |
| R | (x, "done", =, D) |
| E | (x, "source", =, proof) |
| Q | (x, "open", =, topic) |
| A | (x, "action", =, next) |

The unit property is items per unit. The topic property asks whether the topic is open. This profile expresses one goal and item at a site, a total target, one cap, progress, evidence, an unresolved subject and a requested action. The tuple determines all names locally. Repeated argument names, extra claims or labels containing hyphens use long form. A long record with an eligible short expansion is invalid.

## Why the representation is unique

Given a typed record, removing duplicates yields unique sets. Matching the short expansion fixes every slot by projection. If eligible, these slots have one spelling by the letter/digit boundary and the decimal rule. Otherwise the sorted union of names fixes exactly one alias table. Each role's sorted atom encodings and the fixed role order then give one string. The two grammars have disjoint first bytes. In the short form each token has a unique split. In the long form line boundaries, pairs of space-delimited tokens and disjoint value types recover the atoms. Resolving aliases inverts their assignment. Thus decode(encode(M)) = M as sets. A reader checks encode(decode(b)) = b on the original bytes and rejects any other spelling. The Python reference does both. The JavaScript reader is an independent semantic cross-check on valid inputs only.

## JSON interface

Use an object with all eight keys in the order shown in the example below or any other order. Each value is an array of four-element atoms [subject, property, operator, value]. Integer literals are numbers. Names are strings. Duplicate JSON keys are invalid. The command line consumes one record from a file or standard input. Encoding writes exact wire bytes, decoding writes JSON and checking prints OK. Invalid inputs exit nonzero.

```json
{"goal":[["mugs","pack","=","Rome"]],"facts":[["mugs","target","=",40]],"limits":[["mugs","box","<=",8]],"state":[["mugs","state","=","paused"]],"results":[["mugs","done","=",24]],"evidence":[["mugs","source","=","log"]],"questions":[["mugs","open","=","lids"]],"request":[["mugs","action","=","recount"]]}
```

## Version 0.2 · message, logic and session modes

The default `--form jobs` retains the original typed record above. The other profiles select different mathematical domains at the CLI. Pick the domain before comparing records.

### Message

`--form message` encodes a nonempty finite set of nonempty Unicode text bodies. No body contains CR, LF or leading or trailing whitespace. Body equality is exact code-point equality. Inside a body preserve the order of all words, facts and steps. Encode in ascending Unicode scalar order, once per distinct body, UTF-8 with LF between bodies and no terminal newline. The common singleton case has no overhead. The CLI JSON representation is an array of strings. The writer does not deduce linguistic equivalence between different wordings.

### Logic

`--form logic` uses sixteen ordered slots separated by ASCII vertical bars. The roles in order are goal, fact, source, done, blocked, negative, unknown, tentative, must, forbidden, limit, next, request, if, cause and order. Each slot is a set represented by its strictly sorted distinct members separated by semicolons. Omit empty sets in the JSON view and leave their wire slots empty. At least one member is required. A member is an array of nonempty, trimmed text operands without CR, LF, vertical bars or semicolons.

A source member has two operands, with a colon separating the source identifier and claim. Split once at the first colon. An implication or causal edge has two operands separated by `=>`. Split once at the first separator. Order has two or more operands separated by `>`, in execution order. Other members have one operand. Any operand split which fails to return its input tuple is invalid.

The semantics is a product of finite sets. In an execution environment an observation is a symbol. From the union of explicit observations, facts and completions, repeatedly insert b when (a,b) belongs to if and a is present. This monotone map reaches its least fixed point on a finite set. Negative observations form a separate set. Their intersection with closure records a conflict without licensing an arbitrary conclusion. Neither tentative claims nor source references silently become facts. Order denotes the listed precedence edges. Cause records evidence about a cause, without granting an action. Numeric comparison in `logic.bound` operates on finite decimal quantities in the same unit. Quantities embedded in free text need an external interpretation. The logic and jobs forms are separate experiments from the final label-free text.

### Channel

An active map A sends decimal slot identifiers to declared body identifiers. A dictionary D maps each body identifier to an immutable, distinct message. Keys are unsigned decimal strings of at most nine digits without leading zeroes. A state is the pair [A,D]. IDs are part of identity. Only equal typed states have the same spelling.

```text
=0:1,4:2
1 Check the west latch.
2 Keep the cart stationary.
```

A snapshot starts with = followed by a comma-separated numeric-key-sorted slot map. Each subsequent line carries a numeric ID, a space, and its exact body, sorted by numeric ID. A delta begins with +, eight lowercase hex digits for CRC32 of the prior UTF-8 snapshot, a space and the sorted changed slots. An empty right side removes the slot. New definition lines follow. Only changed assignments, removals and previously unseen definitions are legal. The checker rejects an invalid declaration, altered dictionary entry, unknown reference, noncanonical ordering or redundant delta. A missing or mismatched parent produces `NeedSnapshot("FULL")`. The sender supplies a new full snapshot. CRC32 detects accidental drift only. It does not authenticate either party.

Unique serializations follow from unique sorted keys, exact body identity, unambiguous delimiters and the unique set difference for a fixed ordered pair of states. `channel.apply` re-encodes the transition before accepting it. Use `--form state` for snapshots. Use the Python functions `channel.full`, `channel.delta` and `channel.apply` for exchanges.
