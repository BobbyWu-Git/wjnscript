"""Offline report verification. Optional --count uses the four public counters."""
from pathlib import Path
import sys,hashlib,json
from render import BASE,DESIGNS,summary,allrows,legend,read
from acting import B,MODELS,score
from recognition import results
from ablate import tally
from sessions import trace,indexed,add
import channel

def verify(recount=False):
    data=json.loads((B/"results.json").read_text(encoding="utf8"))
    assert len(read())==30
    for m,row in data.items():
        text=legend(m)+"\n".join(allrows(m))
        assert hashlib.sha256(text.encode()).hexdigest()==row["sha256"],m
        if recount:
            assert list(summary(m))==row["tokens"],m
        for model in row["scores"]:
            hit,n,p,raw,_=score(model,m)
            assert (hit,n,p,raw)==tuple(row["scores"][model][k] for k in ["by_probe","correct","weighted","reported"])
    print("Matched",len(data),"frozen sets. Four counters", "recomputed" if recount else "from saved measurements")
    print("30 messages             o200k  cl100k    Qwen DeepSeek    Sol  Astra  Haiku")
    for m in ["normalSol","normalAstra","normalHaiku",*BASE,"ascii","mixed","final"]:
        r=data[m]
        print(f"{m:21} "+ "".join(f"{v:8}" for v in r["tokens"])+" "+ "".join(f"{r['scores'].get(k,{}).get('correct','-'):>6}" for k in MODELS))
    print("Ultra reduction by tokenizer:",[round(100*(1-x/y),2) for x,y in zip(data['final']['tokens'],data['ultra']['tokens'])])
    assert tally(json.loads((B/"drop-replies.json").read_text()))==json.loads((B/"drops.json").read_text())
    signs=results()
    print("No-legend recognition:",sum(all(x.values()) for x in signs.values()),"of",len(signs))
    for seed in range(10):
        peer=state=None
        for new in indexed(allrows("final"),list(trace(seed))):
            frame=channel.delta(state,new) if state else channel.full(new)
            peer=channel.apply(peer,frame)
            assert peer==new
            state=new
    c=json.loads((B/"channel.json").read_text())
    old=data["english"]["session"]["full"][0]
    new=sum(x["both"][0] for x in c["final"]["matched"])
    print(f"300 updates replayed. Recorded two-sided o200k costs {old:,} full English / {new:,} compact.")
    ok=all(5*x<=4*y for x,y in zip(data["final"]["tokens"],data["ultra"]["tokens"])) and all(data["final"]["scores"][m]["weighted"]>=data["ultra"]["scores"][m]["weighted"] for m in MODELS)
    print("20% under Ultra with equal scores:", "PASS" if ok else "MISS")
    print("At most half full English:", "PASS" if 2*new<=old else "MISS")
    print("At most one tenth:", "PASS" if 10*new<=old else "MISS")

if __name__=="__main__":
    if not __debug__:raise SystemExit("do not disable assertions")
    verify("--count" in sys.argv)
