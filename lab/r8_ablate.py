"""Mechanical accounting on the actual jobs. No claims of extra model runs."""
from r8_data import *
from counters import counter
from collections import Counter
FEATURES=("collect","dispatch","book","state","guess","batch")
def bill(job,flags,c):
    rows=fixture(job)
    cost=Counter(written=0,read=0,writes=0,reads=0,notices=0)
    def charge(kind,text):
        if text:
            cost[kind]+=c(text)
            cost["writes" if kind=="written" else "reads"]+=1
    previous={}
    for entry in rows:
        obs=entry["observations"]
        public=collect(obs)
        if "state" in flags and previous:
            public=" ".join(f"{k}={v}" for k,v in obs.items() if previous.get(k)!=v)
        if "collect" not in flags:charge("written",public)
        if "dispatch" not in flags:charge("read",public)
        previous=obs
        safety=notices(entry["notices"])
        if safety:
            charge("read",safety)
            cost["notices"]+=c(safety)
        if entry["kind"]=="check":continue
        pairs=entry["choices"];code=entry["code"]
        if "batch" in flags:
            values=[(code if "book" in flags else describe(pairs,code),code=="0")]
        else:
            values=[(str(k) if "book" in flags else f"The selected record is {pair[k]}.",not k)
                    for pair,k in zip(pairs,bits(code))]
        for text,match in values:
            if "guess" in flags and match:continue
            for key in ("written","read"):charge(key,text)
    return cost

def compute(stage):
    count=counter("o200k_base")
    jobs=[job_at(stage,j+1) for j in range(get(D/stage/"seed.json")["count"])]
    cases={"plain":set(),**{f:{f} for f in FEATURES},"both_scripts":{"collect","dispatch"},
           "prefix":set(FEATURES)-{"guess"},"framed":set(FEATURES)}
    result={name:{k:sum(r[k] for r in bills) for k in ("written","read","writes","reads","notices")}
            for name,flags in cases.items() for bills in [[bill(job,flags,count) for job in jobs]]}
    n=2*len(jobs)
    assert result["prefix"]["written"]==n and result["prefix"]["read"]==n+result["plain"]["notices"]
    write(D/stage/"ablation.json",result)
    print(result)
if __name__=="__main__":compute(sys.argv[1])
