"""Size diagnostics. These never change the decision rule in PLAN.md."""
import tiktoken
from bench import LEGEND, cases, material, prompt

def diagnostics():
    data = cases()
    groups = list(material())
    for name in ("o200k_base","cl100k_base"):
        enc = tiktoken.get_encoding(name)
        def size(text):
            return len(enc.encode(text))
        def savings(smaller,baseline):
            return round(100*(1-smaller/baseline),2)
        print(name)
        print("length, all overlapping windows, pooled saving %")
        for n in range(1,11):
            samples = [data[i:i+n] for i in range(41-n)]
            a = sum(size("\n".join(row[2] for row in group)) for group in samples)
            b = sum(size(LEGEND+"\n".join(row[1] for row in group)) for group in samples)
            print(n,len(samples),savings(b,a))
        raw = sum(size(batch[0]["draft"]) for batch in groups)
        for fmt in ("{site}: {goal} {target} {item}, max {max}/{per}. {state} at {done} ({evidence}). {unknown}? {request}.",
                    "{site} {goal} {target} {item} max {max}/{per} {state} {done} done ({evidence}) {unknown}? {request}"):
            cost = sum(size("\n".join(fmt.format(**row[3]) for row in data[i:i+10])) for i in range(0,40,10))
            print("post hoc size only",fmt.format(**data[0][3]),cost,savings(raw,cost))
        for g in groups:
            print("per batch", {arm:size(s) for arm,s in g[0].items()})
        full = [sum(size(prompt(g,arm)) for g in groups) for arm in ("english","draft")]
        print("with quiz",full,savings(full[1],full[0]))
        # Per-domain comparison with one legend per eight records, unlike the primary mixed blocks.
        for kind in sorted({row[0] for row in data}):
            rows = [row for row in data if row[0]==kind]
            en = size("\n".join(row[2] for row in rows))
            dr = size(LEGEND+"\n".join(row[1] for row in rows))
            print(kind,en,dr,savings(dr,en))

if __name__ == "__main__":
    diagnostics()
