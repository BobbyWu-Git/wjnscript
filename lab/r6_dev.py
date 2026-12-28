"""Offline analysis of forty previously seen free-answer histories, no model scores."""
import r5_read as A,r5b_read as B
from r5_dev import job
from wjnaudit import render
from counters import counter
from pathlib import Path
from collections import Counter
import json,time
def compare():
    out={}
    count=counter("o200k_base")
    for source in ("R3b","R4",A,B):
        cases=[]
        for i in range(1,11):
            if isinstance(source,str):
                raw,qs=job(source,i)
                ins=[]
            else:
                raw,qs=source.history(i),source.keys(i)
                ins=[l for x in source.source(i)["steps"] if x.get("report") for l in x["report"]["insert"].splitlines() if l.strip()]
            task="\n".join(q["q"] for q in qs)
            stats={}
            v=render(raw,task,stats)
            missing=Counter(ins)-Counter(v.splitlines())
            cases.append(dict(full=count(raw),view=count(v),rows=len(ins),missing=sum(missing.values()),**stats))
        name=source if isinstance(source,str) else source.ARMS[-1]
        out[name]=cases
        print(name,[(x["view"],x["missing"]) for x in cases],sum((Counter(x) for x in cases),Counter()),flush=True)
    Path("round6/dev.json").write_bytes((json.dumps(out,indent=1)+"\n").encode())
if __name__=="__main__":compare()
