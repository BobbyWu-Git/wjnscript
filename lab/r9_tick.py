"""Second multi-slot program. Optimize at tick boundaries, independently of the sheet-prefix algorithm.
For the finite horizons every possible group contains at most 12 sheets.
4**7 fits, 4**8 does not. 4**12 fits in two slots.
"""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json
ROOT=Path("round9/finite")
@lru_cache(None)
def act(state,arrive,hold,delay):
    # Entries are differences to the cost of clearing everything. Entry j allows j sheets to wait.
    cohorts,costs=state
    cohorts=(arrive,)+cohorts
    allowed=0 if hold else sum(cohorts[:delay])
    dest=[None]*(allowed+1)
    for keep in range(allowed+1):
        for k in range(max(keep-arrive,0),len(costs)):
            amount=k+arrive-keep
            assert 0<=amount<=12
            payment=0 if not amount else 46410 if amount<=7 else 46412
            total=costs[k]+payment
            if dest[keep] is None or total<dest[keep]:dest[keep]=total
    base=dest[0]
    return ((cohorts[:delay] if allowed else ()),tuple(c-base for c in dest)),base

def solve(delay):
    states={((),(0,)):(1,0,0)}
    plans={():1}
    for tick in range(1,15):
        updated=defaultdict(lambda:[0,0,0])
        nextplans=defaultdict(int)
        for state,(count,total,start) in states.items():
            for z in range(6):
                arrivals,hold=divmod(z,2)
                after,charge=act(state,arrivals,hold,delay)
                u=updated[after]
                u[0]+=count
                u[1]+=total+count*(charge+hold*22868)
                # A change of one group dominates all slot differences in fourteen ticks.
                u[2]+=start+count*(int(charge>20000)*2+hold)
        for pending,num in plans.items():
            for z in range(6):
                arrivals,hold=divmod(z,2)
                pool=tuple(x+1 for x in pending)+(0,)*arrivals
                must=len(pool) if hold else sum(x>=delay for x in pool)
                for send in range(must,len(pool)+1):
                    # Place or omit a cut in each inter-sheet gap within this dispatch.
                    nextplans[pool[send:]]+=num*(1<<max(0,send-1))
        plans=nextplans;states=updated
        volume=sum(c[0] for c in states.values())*2**tick
        price=sum(c[1] for c in states.values())*2**tick
        wakes=sum(c[2] for c in states.values())*2**tick
        yield dict(horizon=tick,delay=delay,cases=volume,plans=plans[()]*2**tick,optimum_tokens=price,wakes=wakes)
def main():
    results=[r for d in range(6) for r in solve(d)]
    original=json.loads((ROOT/"multiple.json").read_bytes())
    assert len(original)==len(results)==84
    for a,b in zip(results,original):
        for key in b.keys()&a.keys():assert a[key]==b[key],(key,a,b)
    print("independent optimum and plan counts agree on",len(results),"rows")
    print({k:sum(r[k] for r in results) for k in ('wakes','plans','optimum_tokens')})
    (ROOT/'tick-check.json').write_text(json.dumps(results,indent=1)+'\n',encoding="ascii",newline="\n")
if __name__=='__main__':main()
