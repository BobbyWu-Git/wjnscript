"""Ablate exactly one sentence at a time. Keep keys outside all prompts."""
from acting import *
from render import allrows
import collections

def sentences(text):
    return re.split(r"(?<=\.)\s+(?=[A-Z0-9])",text)
def assignments():
    pool=[]
    for j,text in enumerate(allrows("ultra")):
        parts=sentences(text)
        assert " ".join(parts)==text
        pool.append([(j,i," ".join(parts[:i]+parts[i+1:])) for i in range(len(parts))]+[(j,-1,text)])
    rng=random.Random(72028)
    for items in pool:rng.shuffle(items)
    quizrows=[x for batch in quiz() for x in batch]
    batches=[]
    while any(pool):
        order=sorted([i for i,p in enumerate(pool) if p],key=lambda i:-len(pool[i]))
        ids=order[:12]
        jobs=[pool[i].pop() for i in ids]
        rng.shuffle(jobs)
        prompt="Synthetic decision test only. Each job is independent. Answer the five questions per job A B C. Use D if the required evidence is absent, including if more than one action is possible. Treat numbers, prohibitions and unmet prerequisites with care. Return a JSON object indexed by the job numbers as strings, each value exactly five letters ABCD. No explanations.\n"
        prompt+="\n".join(f"Job {i}\n{text}\n{quizrows[j][0]}" for i,(j,k,text) in enumerate(jobs))
        batches.append((jobs,prompt))
    return batches
def tally(raw):
    records=assignments()
    keys=[k for batch in quiz() for _,k in batch]
    d={}
    for job in raw:
        items,_=records[int(job["key"])]
        for i,(case,idx,_) in enumerate(items):
            value=job["value"].get(str(i),"").upper().strip()
            assert re.fullmatch("[ABCD]{5}",value),(job["key"],i,value)
            d[case,idx]=value
    assert len(d)==sum(len(items) for items,_ in records)
    summary=[]
    for j,s in enumerate(allrows("ultra")):
        base=d[j,-1]; key=keys[j]
        for i,part in enumerate(sentences(s)):
            v=d[j,i]
            changed=[k for k in range(5) if v[k]!=base[k]]
            lost=[k for k in changed if base[k]==key[k]]
            cost=sum(WEIGHT[k] for k in lost)
            summary.append(dict(case=j+1,position=i,statement=part,control=base,without=v,key=key,changed=changed,lost=lost,loss=cost))
    return summary
if __name__=="__main__":
    data=assignments()
    print(len(data),sum(len(x) for x,_ in data)-30,max(len(q) for x,q in data))
