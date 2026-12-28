"""Replay the held-out test with saved answers and no new inference."""
from r5b_read import *
from counters import NAMES,counts
import statistics,sys

RATES={"Sol":(50,2.5,250),"Astra":(200,10,1000)}

def credits(model,u):
    inp,hit,out=RATES[model]
    cache=u["cached_input_tokens"]
    assert 0<=cache<=u["input_tokens"]
    return ((u["input_tokens"]-cache)*inp+cache*hit+u["output_tokens"]*out)/1e6

def verify(i):
    meta=get(ROOT/"histories"/f"{i:02}.json")
    raw=history(i)
    assert sha(raw)==meta["raw"] and sha(encode(keys(i)))==meta["key"]
    assert inputs(i)[1]==keys(i)
    assert compose(i,meta["scale"])==(raw,meta["bulk_bytes"])
    assert unfold(fold(raw.encode()))==raw.encode()
    visible=excerpt(i)
    guards=Counter(s for s in raw.splitlines() if PROTECT.search(s))
    assert not (guards-Counter(visible.splitlines()))
    return meta,sum(guards.values())

def compute(saved=None):
    check()
    cases=[]
    for i in range(1,11):
        meta,protected=verify(i)
        s=judge(i)
        local=saved["cases"][i-1] if saved else {}
        c=dict(topic=meta["topic"],protected=protected,types=[q["kind"] for q in keys(i)],scores=s,
               bytes=len(history(i).encode()),bulk=meta["bulk_bytes"],
               bodies=local.get("bodies") or [list(counts(x)) for x in (history(i),excerpt(i))])
        for m,arm in PAIRS:
            d=get(path(i,m,arm))
            p=prompt(i,arm)
            assert d["digest"]==sha(p) and d["model"]==MODELS[m]
            u=d["usage"]
            tokens=local[m][arm]["tokens"] if saved else list(map(sum,zip(counts(p),counts(d["answer"]))))
            c.setdefault(m,{})[arm]=dict(seconds=d["seconds"]+d["prep_seconds"],prep=d["prep_seconds"],
                tokens=tokens,answer=sha(d["answer"]),usage=u,answers=len(parse(d["answer"]) or []))
        cases.append(c)
    result={}
    for m in MODELS:
        arms=result[m]={}
        for arm in ARMS:
            entries=[c[m][arm] for c in cases]
            usage=sum((Counter(v["usage"]) for v in entries),Counter())
            usage.setdefault("cached_input_tokens",0)
            scores=[c["scores"][m][arm] for c in cases]
            by_kind={k:sum(x for c,marks in zip(cases,scores) for t,x in zip(c["types"],marks) if t==k)
                     for k in ["action","join","paraphrase","absence"]}
            arms[arm]=dict(right=sum(by_kind.values()),first=sum(v[0] for v in scores),by_kind=by_kind,
                tokens=list(map(sum,zip(*(e["tokens"] for e in entries)))),usage=dict(usage),
                provider=usage["input_tokens"]+usage["output_tokens"],credits=credits(m,usage),
                median=round(statistics.median(v["seconds"] for v in entries),3),
                seconds=round(sum(v["seconds"] for v in entries),3),prep=round(sum(v["prep"] for v in entries),3))
        a,b=arms["full"],arms["ledger"]
        arms["passes"]=dict(accuracy=b["right"]>=a["right"]-2,
            size=all(y*5<=x for x,y in zip(a["tokens"],b["tokens"])),provider=b["provider"]<a["provider"])
        arms["paired"]={f"{x}{y}":sum(pair==(x,y) for c in cases for pair in zip(c["scores"][m]["full"],c["scores"][m]["ledger"]))
                        for x in (0,1) for y in (0,1)}
    return dict(cases=cases,results=result,passed=all(all(v["passes"].values()) for v in result.values()))

def main():
    path=ROOT/"result.json"
    recalc="--count" in sys.argv
    result=compute(None if recalc else get(path))
    if recalc and not path.exists():put(path,encode(result))
    assert result==get(path)
    print(json.dumps(result["results"],indent=1))
    print("Replay verified, 10 exact recoveries. Gate", "PASS" if result["passed"] else "MISS")
if __name__=="__main__":main()
