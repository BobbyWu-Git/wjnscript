"""Symbolic exact search with any number of symbols per batch. Counts all public traces."""
from wjnplan import *
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
import json,itertools,sys
from r9_verify import plan_counts
ROOT=Path("round9/finite")
PAIR=SENDER+CLERK
@lru_cache(None)
def cost(m):return PAIR+2*width(m)
@lru_cache(None)
def step(d,state,a,w):
    # Ages of eligible releases, plus translation-invariant cost of optimal prefixes.
    ages,vec,queue=state
    ages=list(ages);vec=list(vec);queue=list(queue)
    for k in range(a):
        ages.append(0);queue.append(0)
        vec.append(min(x+cost(m) for m,x in enumerate(reversed(vec),1)))
    v=vec[-1];sent=0
    if queue and (w or queue[0]==d):
        sent=cost(len(queue));queue=[]
    z=next((i for i,b in enumerate(ages) if b<d),len(ages)) if not w else len(ages)
    ns=(tuple(x+1 for x in ages[z:]),tuple(x-v for x in vec[z:]),tuple(x+1 for x in queue))
    return ns,v,sent

def aggregate(n,d):
    # Track the minimum, excess over optimum, total cost and a counterexample.
    empty=((),(0,),())
    states={(empty,0):(1,0,0)}
    allplans=plan_counts(n,d,2*n)
    for h in range(1,n+1):
        nxt={}
        for (key,diff),(count,bill,example) in states.items():
            for a,w in itertools.product(range(3),range(2)):
                nd,v,m=step(d,key,a,w)
                delta=diff+m-v
                k=nd,delta
                c,b,e=nxt.get(k,(0,0,example*6+2*a+w))
                nxt[k]=(c+count,b+bill+count*(v+w*OPERATOR),e)
        states=nxt
        raw=best=gaps=maxgap=ex=0
        for (state,diff),(count,bill,example) in states.items():
            delta=diff+(cost(len(state[-1])) if state[-1] else 0)
            assert delta>=0
            if delta>maxgap:maxgap=delta;ex=example
            best+=bill;raw+=count
            if delta:gaps+=count
        assert raw==6**h
        yield dict(horizon=h,delay=d,cases=raw*2**h,plans=next(allplans)*2**h,
                   optimum_tokens=best*2**h,eager_gaps=gaps*2**h,max_token_gap=maxgap,example=ex)
def events(key,h):
    a=[]
    for k in range(h):
        key,y=divmod(key,6)
        a.append((y//2,bool(y%2),False))
    return a[::-1]
def check_small(n):
    for h in range(1,n+1):
        for d in range(6):
            row=list(aggregate(h,d))[-1];s=0
            for k in range(6**h):
                e=events(k,h)
                actions,bill=plan(e,d);verify_literal_calendar(e,actions,d)
                single=list(schedule_stream(e,d))
                verify_literal_calendar(e,single,d)
                s+=bill
                assert bill<=sum(PAIR+2 if r=='review' else OPERATOR for _,r,m in single)
            assert s*2**h==row['optimum_tokens']
if __name__=="__main__":
    check_small(5)
    rows=[r for d in range(6) for r in aggregate(14,d)]
    for r in rows:
        visits=events(r["example"],r["horizon"])
        batch,bill=plan(visits,r["delay"])
        verify_literal_calendar(visits,batch,r["delay"])
    (ROOT/"multiple.json").write_text(json.dumps(rows,indent=1)+'\n',encoding="ascii",newline="\n")
    print({k:sum(r[k] for r in rows) for k in ("cases","plans","optimum_tokens","eager_gaps")})
    print(next((r for r in rows if r['eager_gaps']),None))
