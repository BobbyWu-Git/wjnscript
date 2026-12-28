"""One-command offline replay. Use --count to recompute token counts and TOON with dependencies."""
import argparse
import json
from bench import ROOT, ARMS, MODELS, material, cases
from quiz import evaluate
from wjnscript import decode, encode

def measurements():
    import tiktoken
    groups = list(material())
    out = dict(toon=[g[0]["toon"] for g in groups], counts={})
    for name in ("o200k_base","cl100k_base"):
        enc = tiktoken.get_encoding(name)
        out["counts"][name] = {arm:[len(enc.encode(g[0][arm])) for g in groups] for arm in ARMS}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--count",action="store_true")
    args = ap.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O for verification")
    frozen = json.loads((ROOT/"measurements.json").read_text(encoding="utf8"))
    if args.count:
        assert measurements() == frozen, "measurement drift"
        print("Recomputed TOON and token counts match.")
    else:
        print("Offline replay using recorded token counts. Add --count for fresh tokenization.")
    for _,wire,_,_ in cases():
        assert encode(decode(wire)) == wire
    print("40/40 canonical handoffs. Scoring 32 saved replies against regenerated prompts and keys.")
    scores = evaluate(ROOT/"answers",saved_toon=frozen["toon"])
    held = all(scores[m,"draft"] >= scores[m,"english"]-4 for m in MODELS)
    print("Tokenizer       English   JSON   TOON   WJNscript   Saving")
    for name,counts in frozen["counts"].items():
        e,j,t,d = (sum(counts[a]) for a in ARMS)
        print(f"{name:15} {e:7} {j:6} {t:6} {d:10} {100*(1-d/e):7.2f}%")
        held &= 10*d <= 7*e
    print("PASS" if held else "FAIL","| four ten-message batches, one legend per batch")
    return int(not held)

if __name__=="__main__":
    raise SystemExit(main())
