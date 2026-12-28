"""Compare separators in a pilot that is not part of the scored data."""
import tiktoken

encs = [tiktoken.get_encoding(x) for x in ("o200k_base", "cl100k_base")]
for sep in (" ", ",", ":", "|", "/", ".", "→", "∈", "≤", "\n", ""):
    print(ascii(sep), *[len(e.encode(sep.join("file notes Oslo 65 folder 7 active 21 list ink read".split()))) for e in encs])
for join in (" ", "/", "<=", "≤", "=", ""):
    print("bound", ascii(join), *[len(e.encode(" folder"+join+"7 active")) for e in encs])
