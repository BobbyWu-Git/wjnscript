"""Verify and cost a complete R8 run without new inference."""
from r8_run import *
from replay_round5 import credits
from counters import NAMES,counter
from collections import Counter
import math,statistics
def boundaries(c,row,n):
    d=row["raw"]
    extra=sum(c(x) for x in d["pre"])
    sent=0
    if n==0:sent=c(d["answer"])+extra
    elif n==1:sent=c(d["answer"])-c(row["artifact"])+extra
    return dict(write=sent,read=c(row["incoming"]),output=c(d["answer"])+extra,
                input=c(row["prefix"]+row["body"]),instruction=c(row["prefix"]),
                context_delta=c(row["prefix"]+row["body"])-c((row["prefix"]+row["body"]).removesuffix(row["incoming"])))
def sumrows(items):
    return {k:sum(d[k] for d in items) for k in items[0]}

def job_result(stage,i,arm,saved):
    job,steps,sc=execute(stage,i,arm,measure=saved is None)
    turns=[]
    for n,row in enumerate(steps):
        d=row["raw"];u=d["usage"]
        sizes=saved["turns"][n]["sizes"] if saved else {name:boundaries(counter(name),row,n) for name in NAMES}
        turns.append(dict(digest=d["digest"],answer=sha(json.dumps([d["pre"],d["answer"]])),sizes=sizes,
                          receipt=sha(json.dumps(d)),seconds=d["seconds"],usage=u))
    by_counter={name:sumrows([turn["sizes"][name] for turn in turns]) for name in NAMES}
    totals=by_counter[NAMES[0]]
    cost=sum(credits("Sol",turn["usage"]) for turn in turns)
    inp=sum(t["usage"]["input_tokens"] for t in turns)
    out=sum(t["usage"]["output_tokens"] for t in turns)
    stats=dict(written=totals["write"],read=totals["read"],delivered=sum(bool(s) for s in sc["deliveries"]),
               wakes=len(turns),instructions=totals["instruction"],exchange=totals["input"]+totals["output"],
               all_written=totals["output"],all_read=totals["input"],cli=inp+out,
               cached=sum(t["usage"]["cached_input_tokens"] for t in turns),credits=cost,
               seconds=sum(t["seconds"] for t in turns),asked=sc["asked"],done=int(sc["done"]))
    return dict(scores=sc,turns=turns,stats=stats,by_counter=by_counter)
def build(stage,saved=None):
    if stage=="new":check_freeze()
    size=get(D/stage/"seed.json")["count"]
    bounds=get(D/stage/"bounds.json")
    doc=[]
    for i in range(1,size+1):
        d={}
        for a in ARMS:
            d[a]=job_result(stage,i,a,saved["jobs"][i-1][a] if saved else None)
        doc.append(d)
    summary={a:sumrows([j[a]["stats"] for j in doc]) for a in ARMS}
    comparison={}
    for name in NAMES:
        floor=sumrows([r[name] for r in bounds])
        v={}
        for a in ARMS:
            x=sumrows([j[a]["by_counter"][name] for j in doc])
            v[a]=dict(**x,both=x["write"]+x["read"])
        v["bound"]=dict(**floor,both=floor["write"]+floor["read"])
        comparison[name]=v
    x=summary["relay"]
    return dict(jobs=doc,summary=summary,comparison=comparison,planned=2*size,
                pass_accuracy=x["done"]>=summary["normal"]["done"],
                pass_size=all(10*v["relay"]["both"]<=v["ultra"]["both"] for v in comparison.values()))

def main(stage,count=False):
    path=D/stage/"result.json"
    data=build(stage,None if count else get(path))
    if count:write(path,data)
    assert get(path)==data
    for arm,info in data["summary"].items():print(arm,info)
    print("Bound",data["comparison"][NAMES[0]]["bound"],"accuracy",data["pass_accuracy"],"size",data["pass_size"])
    for i,d in enumerate(data["jobs"],1):
        if not d["relay"]["scores"]["done"]:print("relay miss",i,d["relay"]["scores"])
if __name__=="__main__":main(sys.argv[1],"--count" in sys.argv)
