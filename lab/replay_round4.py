"""Offline verification of Round 4 with optional four-counter retokenization."""
from r4_grade import *
from r4_cases import case,compose
from counters import counts,NAMES
from r4_writer import INSTRUCTION,seeds
import statistics
def checked(i):
    meta=json.loads((ROOT/"histories"/f"{i:02}.json").read_text())
    info=json.loads((ROOT/"writer"/f"{i:02}.json").read_text())
    assert info['digest']==sha(INSTRUCTION.replace("ASSIGNMENT",seeds()[i-1].split("|",1)[1]))
    assert sha(history(i))==meta["sha256"]
    assert history(i)==compose(i,meta["lines_per_report"])
    assert sha(encode(keys(i)))==meta["key_sha256"]
    assert case(i)[1]==keys(i)
    return meta

def ledger(i,m,arm,recount,previous):
    turns=[]
    first=prompt(i,arm)
    request=want(reply(m,i,arm)["answer"]) if arm=="notes" else []
    for t in range(1+bool(request)):
        d=reply(m,i,arm,t)
        if t:
            text,hits=again(i,request)
            assert [(x['term'],x['hit'],x['truncated']) for x in hits]==[(x['term'],x['hit'],x['truncated']) for x in d['lookups']]
        else:text=first
        assert sha(text)==d["digest"] and d["model"]==MODELS[m]
        if recount:
            n=list(map(sum,zip(counts(text),counts(d["answer"]))))
        else:n=previous["turns"][t]["counts"]
        turns.append(dict(counts=n,reply=sha(d["answer"]),lookups=len(d["lookups"]),empty=sum(not x["hit"] for x in d["lookups"]),
                          seconds=d["seconds"]+d["prep_seconds"],provider=d["usage"]["input_tokens"]+d["usage"]["output_tokens"]))
    return dict(turns=turns,total=list(map(sum,zip(*(turn["counts"] for turn in turns)))),
                count=len(answers(m,i,arm)),seconds=sum(z["seconds"] for z in turns),provider=sum(z["provider"] for z in turns))

def build(recount,stored):
    check_freeze()
    out=[]
    for i in range(1,11):
        meta=checked(i)
        scores=score(i)
        d=dict(case=i,topic=meta["topic"],types=[q['kind'] for q in keys(i)],scores=scores,
               view=list(counts(view(i))) if recount else stored["cases"][i-1]["view"])
        for m,a in PAIRS:
            d.setdefault(m,{})[a]=ledger(i,m,a,recount,stored["cases"][i-1][m][a] if stored else None)
        out.append(d)
    result={}
    for m in MODELS:
        r={}
        for arm in ("full","notes"):
            items=[x[m][arm] for x in out]
            typ={k:sum(sum(v for v,t in zip(x["scores"][m][arm],x["types"]) if t==k) for x in out) for k in ("action","join","paraphrase","absence")}
            r[arm]=dict(tokens=list(map(sum,zip(*(x["total"] for x in items)))),right=sum(typ.values()),by_kind=typ,
                        first=sum(x["scores"][m][arm][0] for x in out),provider=sum(x["provider"] for x in items),
                        median_seconds=round(statistics.median(x["seconds"] for x in items),3),
                        fetch_batches=sum(len(x["turns"])-1 for x in items),lookups=sum(z['lookups'] for x in items for z in x["turns"]),
                        misses=sum(z['empty'] for x in items for z in x["turns"]))
        r["passes_accuracy"]=r["notes"]["right"]>=r["full"]["right"]-2
        r["passes_size"]=all(5*c<=b for b,c in zip(r["full"]["tokens"],r["notes"]["tokens"]))
        result[m]=r
    return dict(cases=out,models=result,passed=all(x["passes_accuracy"] and x["passes_size"] for x in result.values()))
def main():
    if not __debug__:raise RuntimeError("Verification needs assertions")
    p=ROOT/"result.json"
    stored=json.loads(p.read_text()) if p.exists() else None
    write="--record" in sys.argv
    if not write and not stored:raise ValueError("No saved result")
    fresh=build(write or "--count" in sys.argv,stored)
    if write:put(p,encode(fresh))
    else:assert fresh==stored
    print("Gate:", "PASS" if fresh["passed"] else "MISS")
    for m,stats in fresh["models"].items():
        print(m,stats)
if __name__=="__main__":main()
