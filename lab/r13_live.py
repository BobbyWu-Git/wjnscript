from r13_receipt import *
from pathlib import Path
from r11_floor import bits
from r8_report import save
def entries(turns):
    return "\n".join(body(m) for m in turns)
def run_live(stage,live=False):
    folder=root(stage)
    spec=get(folder/"candidate.json")
    rule=spec["rule"];method=spec["method"]
    j=conversation();items=j["messages"]
    spot=folder/"practice"
    target=spec["prompt"]+"\n" if "prompt" in spec else "Compress the notes as far as possible, target 16 tokens each. Never sacrifice facts or identifiers.\n"
    q=rule+"\n"+header(j)+target+"""Send exactly 50 nonempty unnumbered lines, one per entry in the same order. The service separately copies literal notices, outside your budget. Preserve a lone period unchanged. Preserve numbers, units and backtick-delimited code exactly. No introductory text.
"""+entries(items)
    tx=ask(spot/"sender.json",q,live)
    written=tx["answer"][-1]
    lines=parse(written,50)
    ok=all(lines)
    delivery=[(s+" "+literal(m)).rstrip() for s,m in zip(lines,items)] if ok else [raw(m) for m in items]
    packed="\n".join(delivery)
    both=[a+b for a,b in zip(ct(written),ct(packed))]
    ratio=[x/y for x,y in zip(both,basic("ultra")["total"])]
    print(stage,"paired",both,ratio,flush=True)
    # For the first full trial always read. Later resize screens with no chance of admission need no model.
    if stage!="r13" and max(ratio)>.70 and not spec.get("read_always"):
        return dict(width=50,ok=ok,written=ct(written),read=ct(packed),both=both,ratio=ratio,book=ct(rule),graded=False)
    q2=trained(j,delivery,rule+"\n")
    rx=ask(spot/"reader.json",q2,live)
    recorded=recover(delivery,rx['answer'][-1])
    grades=fair(list(zip(items,delivery,recorded)),spot/"grades",live)
    rec=[]
    for i,m in enumerate(items):
        rec.append(dict(source=raw(m),wire=delivery[i],notice=literal(m),received=recorded[i],right=bool(grades["judgments"][str(i)]["right"] and ok)))
    if live:write(spot/"archive.json",dict(prior=j["prior"],records=rec))
    else:assert get(spot/"archive.json")==dict(prior=j["prior"],records=rec)
    v=dict(width=50,ok=ok,written=ct(written),read=ct(packed),both=both,ratio=ratio,book=ct(rule),
           right=sum(r["right"] for r in rec),cli=sum(x["usage"]["input_tokens"]+x["usage"]["output_tokens"] for x in (tx,rx)),
           credits=sum(credits("Astra",x["usage"]) for x in (tx,rx)),graded=True)
    return v
if __name__=="__main__":
    stage=sys.argv[1];live='live' in sys.argv
    validate(False)
    if stage=='r13':
        best=get(root(stage)/"champion.json")
        write(root(stage)/"candidate.json",dict(method="evolved",rule=best["rule"]+" Explicit owner overrides scope. Mark clock vs duration. Keep unique item names across revisions. Use then for ordering rather than >."))
    v=run_live(stage,live)
    if live:write(root(stage)/"gate.json",v)
    print(v)
