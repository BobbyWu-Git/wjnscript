# WJNscript structured jobs

**41.17% fewer handoff tokens. 400/400 answers on each model, matching terse English.** This held for 40 short, structured jobs sent ten at a time. Sending just one with its legend cost **62–64% more** than English.

| Format | o200k_base | cl100k_base | GPT-6.2 Sol | GPT-6.3 Astra |
|---|---:|---:|---:|---:|
| Terse English | 1,030 | 1,042 | 400/400 | 400/400 |
| Minified JSON | 1,893 | 1,903 | 399/400 | 400/400 |
| TOON | 1,038 | 1,034 | 400/400 | 400/400 |
| WJNscript short form | **606** | **613** | 400/400 | 400/400 |

Run this from the project directory with Python 3.10 or later.

```sh
python reproduce.py
```

The offline replay checks all 40 wire records, rebuilds the prompts, checks their digests, scores 32 saved replies and computes savings from recorded counts. It needs no credentials, packages or network. Fresh tokenization and new model runs are separate options below.

![Token savings by number of messages sharing one legend](payback.svg)

## Read a handoff

> Pack 40 mugs in Rome, max 8/box. Paused, 24 done per log. Lids? Recount.

```text
pack mugs Rome40 box8 paused24 log lids recount
```

The receiver sees this instruction once per batch.

```text
Fields: goal verb, item, site+target count, unit+max per unit, state+done count, evidence, unresolved topic, requested verb.
```

The number beside Rome is the target, the number beside box is the cap and the number beside paused is progress. The last three words give the source, open topic and next action. The words carry domain meanings. Their positions and the numeric relations carry the structure.

WJNscript represents eight sets of statements. Jobs outside that pattern declare names once and refer to them by letter. The [specification](SPEC.md) defines their meaning and explains why each typed record has one byte representation. Only the short form was measured for model comprehension.

```sh
python wjnscript.py encode example.json
python wjnscript.py decode example.wjn
python wjnscript.py check example.wjn
python -m unittest -v test_wjnscript
```

The package and command are both named `wjnscript`. After installation, use `wjnscript check example.wjn`. The codec uses only Python's standard library. The last command also needs Node.js for an independent reader. It exercises 5,000 seeded records, both wire forms, input rejection, CLI behavior and all measured messages. Wire files have no final newline. See [example.json](example.json) for the expanded form.

## How far does the result travel?

- **Batch size matters.** One 31-token explanation per ten records adds 124 tokens. Without those explanations the four payloads total 482 and 489. Sharing a single explanation across all 40 gives 516 and 523, including newlines. The first pair just breaks even. Pooling every overlapping window of each size gives payback at three records and 30% savings at six.
- **English matters.** A second, unscored compression of the same information to fragments such as “Rome pack 40 mugs max 8/box paused 24 done (log) lids? recount” totals 861 and 875 tokens. Against that, savings fall to **29.62% and 29.94%**, below the target. This sensitivity check followed the frozen comparison.
- **What gets counted matters.** With identical quiz instructions and questions included, the reductions are 15.29% and 15.21%. Token counts use two public encodings. They exclude service wrappers, hidden instructions and replies. They do not predict a bill.
- **Scope matters.** Packing, transport, inspection, scheduling and archiving all use the same count-and-cap pattern with short labels. Two related models retrieved explicit facts in a small synthetic sample. This does not establish statistical equivalence, reasoning ability, accuracy on long-form messages or reliable generation. No training was involved.
- **Meaning has limits.** Names are case-sensitive. The vocabulary is local, with at most 26 distinct names per record, ASCII labels and unsigned integers up to nine digits. Receivers still need to agree on the job vocabulary. The codec checks structure and spelling. It cannot establish whether a claim is true.

## Repeat the experiment

[PLAN.md](PLAN.md) sets the threshold and reviews related work. [cases.txt](cases.txt) contains 40 hand-written pairs. Both machine-readable baselines describe the same 11 values. JSON uses minified named objects. The official TOON encoder shares one tabular header per batch. Each quiz asks ten of eleven field questions per row in a seeded order. All formats get identical questions, ordering and scoring rules. No answer key or competing format appears in a prompt.

The four ten-record batches ran in fresh, read-only Codex CLI sessions per model and format (CLI 0.177.1, low reasoning). Each first completed response is in [answers/](answers/). Some requests retried after rate limiting. Scores compare lowercased, whitespace-separated answer tokens at each row and position. Missing answers score zero. One JSON response gave 18 for Cairo's completed count of 27. No second design round was needed under the predeclared rule.

For fresh counts install the pinned dependencies in a clean Python environment with Node.js 22+ and npm. The first tokenization fetches public tokenizer data. No model weights are required.

```sh
python -m pip install -r requirements.txt
npm ci --ignore-scripts --no-audit --no-fund
python reproduce.py --count
python bench.py
python sensitivity.py
python signs.py
python general_signs.py
```

The separator pilot used 14 tokens with spaces on each encoding versus 32 with ∈. Attaching a number to a word saved a token in the bound pilot. ASCII comparison signs avoided the extra cl100k_base cost of ≤, ≥ and ≠. Uppercase role initials tied lowercase. The header mark tied the other tested marks. Line breaks delimit role sets for readability. These are local measurements, with no claim of global optimality.

**Optional online inference** uses a signed-in Codex CLI subscription. Running `python quiz.py --live new-answers` sends the synthetic prompts to the two named models, consumes subscription quota and saves new replies in a separate folder. Reusing that folder resumes incomplete runs. Model availability and results can change.

Built with AI agents directed by Bobby Wu. [MIT license](LICENSE).
