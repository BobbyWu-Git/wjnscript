# Folding working histories

The command produces a **reading view** and a **complete local store**. A reader can miss information in the view. The store preserves the original bytes. Keep it available until the work is complete. No inference or network call is used by these five commands.

```sh
wjnscript fold run.log
wjnscript view run.log.wjn
wjnscript find run.log.wjn "payment hold" "exit 1"
wjnscript fetch run.log.wjn "@7:4-18"
wjnscript unfold run.log.wjn -o restored.log
```

From a checkout, use `python wjnscript.py` in place of `wjnscript`. Fold writes the view to stdout and saves a sibling file with .wjn appended. Use `-o` to choose the store path. Unfold without `-o` writes the original bytes to stdout. An existing output is never overwritten. Use the explicit output path in shells that re-encode redirected text. Store files contain all original data, including lines omitted from the view. Treat them like the input and only open stores from trusted sources.

## How to read it

An address like @7 identifies one block. A command begins at a line starting with dollar and space. Long text without that convention is split into 128-line pages. Line numbers in a block start at 1, including the command itself. A reference =@5 means an exact repeat of the earlier body. A delta names the previous version with the first edited line and numbers of removed and added body lines. A path prefix has one local declaration. A multiplication mark counts identical consecutive lines. A shorter line ending with an ellipsis needs inspection.

Find is literal and case-sensitive. It returns up to six matches per term, collapsing adjacent identical hits. A matching homogeneous JSON row can be returned as a single record. Searches can miss synonyms. Empty results do not establish absence. Use fetch for a complete block or interval and unfold to check the original if the scope or order of a decision matters. Read the newest authoritative record before acting. Check both sides of a change, especially when an instruction was superseded.

## Exactness boundary

The WJNF version 1 container has a five-byte magic/version marker, a 32-byte SHA-256 of the original and a zlib-compressed JSON body. It stores repeated line atoms by index, repeated runs as pairs, long path prefixes as dictionary references, recognized timestamps and event IDs as differences, repeated file reads as changes from a referenced version, and column names once per compatible JSON table. The table path is used only when reserialization matches the original. Unrecognized formats use the line stream. Python surrogate escaping preserves bytes that are not valid UTF-8. Fold verifies a reconstruction before writing. Unfold checks the digest and rejects truncated or trailing data. A digest is a correctness check, not proof of authenticity.

The writer does not infer semantic equivalence between differently worded statements. The exact representation keeps order and multiplicity while sharing repeated material. The viewing policy is a separate, lossy projection. Fetch and find are text interfaces. Unfold is the exact byte interface. The implementation works in memory. A high-entropy file or a very small file may be larger in the store than on disk uncompressed.

## Reproduction

```sh
python replay_context.py
python -m unittest test_fold
```

The replay verifies content and key digests, all round trips and original scores. Add `--count` with the dependencies in requirements.txt to rerun the four public counters and reconstruct the held-out prompts. The original model replies and grading decisions are stored. No model or account is needed for replay. Scripts marked live or calling a subscription CLI are for separately authorized new trials only. Do not run them for verification.

The initial set uses [Click 8.1.7](https://github.com/pallets/click/tree/874ca2bc1c30d93a4ac6e36a15ed685eafe89097) with [BSD notice](upstream/LICENSE.rst), including the original optparse attribution in parser.py. The second set includes public Python standard-library excerpts under the [Python 3.13.7 distribution terms](unseen/PSF-LICENSE.txt). Contact strings in displayed source are redacted. These projects and records are fictional, independent of the upstream maintainers.
