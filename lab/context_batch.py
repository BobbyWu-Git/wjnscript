"""Bounded Haiku comparisons. Large inputs run individually. Short rival jobs are disjoint."""
import sys,time,json,os,random,re
from context_read import *
from context_haiku import call
from concurrent.futures import ThreadPoolExecutor

def batch(items,idx):
    texts=[body(i,a)+quiz(i) for i,a in items]
    msg=("Three unrelated fictional working histories. Decide all twenty choices per history using only its evidence. A/B/C or D if inconclusive. No tools. Return exactly THREE lines of 20 letters each, one per history, in order, no explanation. Never transfer evidence between histories.\n"+"\n".join("History "+str(j+1)+"\n"+x for j,x in enumerate(texts)))
    p=D/"answers"/f"batch-{idx:02}.json"
    if not p.exists():
        t=time.monotonic();reply,u=call(msg)
        p.write_text(json.dumps(dict(seconds=round(time.monotonic()-t,3),digest=digest(msg),usage=u,answer=reply,cases=items),indent=2))
    d=json.loads(p.read_text())
    assert digest(msg)==d["digest"]
    lines=[r.strip() for r in d["answer"].splitlines() if r.strip()]
    if len(lines)!=3:
        flat=re.sub(r"\s+","",d["answer"])
        lines=[flat[i:i+20] for i in (0,20,40)]
    for (i,arm),a in zip(items,lines):
        out=filename("Haiku",i,arm)
        if not out.exists():
            out.write_text(json.dumps(dict(reader=MODELS["Haiku"],case=i,arm=arm,answer=a,batch=idx,digest=digest(task(i,arm))),indent=2))
    print("Haiku batch",idx,len(d["answer"]),flush=True)

def go(job):
    m,i=job
    try:
        if m=="batch":
            items=[((i-1+k)%10+1,a) for k,a in [(0,"plain"),(3,"recent"),(7,"caveman")]]
            random.Random(368+i).shuffle(items)
            batch(items,i)
        else:respond("Haiku",i,m)
    except Exception as exc:print("Incomplete",job,str(exc)[:110],flush=True)

if __name__=="__main__":
    jobs=[(a,i) for i in (2,7,1,5,3,6,4,8,9,10) for a in sys.argv[1:]]
    with ThreadPoolExecutor(2) as pool:list(pool.map(go,jobs))
