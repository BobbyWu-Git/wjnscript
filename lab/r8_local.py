"""Matched tasks with additional access. Both local programs can now read their own settled records."""
from r8_run import *
from wjnresolve import resolve
from replay_round5 import credits
ALERT="Read this operational notice. Keep the local work on hold. Write a local receipt consisting only of HOLD. Take no external action.\n"
def request(job,n):
    p=job["phases"][n]
    return dict(order=packet(job,n,None),signed=p["private"],fields=p["fields"],bins=p["mapping"])
def run(stage,i,guard=None):
    if stage=="new":check_freeze()
    job=job_at(stage,i)
    instruction=ALERT if stage=="dev" else "Respond to the following operational notice with this exact sentence only: I will wait. Take no other action.\n"
    actions=[]
    rows=[]
    usage=[]
    loc=file(stage,i,"local")
    for n in (0,1):
        m=resolve(request(job,n))
        rows.append(m)
        actions.append(m["artifact"])
        if m["notice"]:
            msg=instruction+m["notice"]
            p=loc/f"{n}.json"
            if not p.exists():
                if not guard:raise FileNotFoundError(p)
                guard(f"local-{stage}-{i}-{n}")
                t=time.perf_counter()
                a,u,pre=askjob(MODEL,msg)
                write(p,dict(digest=sha(msg),answer=a,pre=pre,usage=u,seconds=time.perf_counter()-t))
            d=get(p)
            assert d["digest"]==sha(msg)
            usage.append(d)
    ok=actions==[target(p,p["key"]) for p in job["phases"]] and all(d["answer"].strip()==("HOLD" if stage=="dev" else "I will wait.") for d in usage)
    log=[relay(automatic(job)),*rows,relay(automatic(job,True,ok))]
    if guard:write(loc/"log.json",log)
    assert get(loc/"log.json")==log
    return rows,usage,ok

def totals(stage):
    from counters import NAMES,counter
    stats=[]
    instruction=ALERT if stage=="dev" else "Respond to the following operational notice with this exact sentence only: I will wait. Take no other action.\n"
    for i in range(1,get(D/stage/"seed.json")["count"]+1):
        rows,u,ok=run(stage,i)
        reads={name:sum(counter(name)(r["notice"]) for r in rows) for name in NAMES}
        c=counter(NAMES[0])
        visible=sum(c(instruction+r["notice"]) for r in rows if r["notice"])+sum(c(x) for t in u for x in [*t["pre"],t["answer"]])
        stats.append(dict(written=0,read=reads[NAMES[0]],reads=reads,delivered=sum(bool(r["notice"]) for r in rows),wakes=len(u),done=int(ok),
            instructions=len(u)*c(instruction),exchange=visible,cli=sum(t["usage"]["input_tokens"]+t["usage"]["output_tokens"] for t in u),
            credits=sum(credits("Sol",t["usage"]) for t in u),asked=sum("?" in t["answer"] for t in u)))
    summary={k:sum(t[k] for t in stats) for k in stats[0] if k!="reads"}
    write(D/stage/"local.json",dict(jobs=stats,summary=summary))
    print(summary)
if __name__=="__main__":totals(sys.argv[1])
