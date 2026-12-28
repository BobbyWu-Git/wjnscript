"""Match budgets and count all automatic evidence requests. No scoring keys enter retrieval."""
from context_read import *
from counters import counts,counter
from wjnfold import *
from context_rivals import baseline
import statistics,collections
H=D/"arms"
def put(i,m,s):
    (H/f"{i:02}-{m}.txt").write_bytes(s.encode())

def lookup(i,text):
    # Index lookup is offered symmetrically to both size-matched representations.
    tags=list(dict.fromkeys(re.findall(chr(96)+"([^"+chr(96)+"]+)"+chr(96),quiz(i))))
    request="find "+json.dumps(tags,ensure_ascii=False)+"\n"
    result=search(text.encode(),tags)
    return request,result
def evidence(i,source):
    query,result=lookup(i,source)
    return "\nLocal evidence request\n"+query+result+"\n"
def audit(i,t):
    m=json.loads((D/"manifest.json").read_text())[i-1]
    assert m["sha256"]==digest(t)
    assert m["key_sha256"]==digest(json.dumps(questions(i),sort_keys=True))
    blob=fold(t.encode())
    assert unfold(blob)==t.encode()
    return blob
def budget(text,n):
    enc=counter("o200k_base")
    if enc(text)<=n:return text
    lo,hi=0,len(text)
    while lo<hi:
        j=(lo+hi+1)//2
        if enc(text[:j])<=n:lo=j
        else:hi=j-1
    return text[:lo].rstrip()
def recent(t,n):
    parts=list(blocks(t))
    start="".join(parts[0][3]);tail=""
    for _,_,_,lines,_ in reversed(parts[1:]):
        step="".join(lines)
        if counts(start+step+tail)[0]>n:break
        tail=step+tail
    return start+tail
def designs():
    results=[]
    for i in range(1,11):
        t=raw(i);payload=audit(i,t)
        recovered=unfold(payload).decode()
        request,res=lookup(i,recovered)
        rec=dict(case=i,bytes=len(t.encode()),store=len(payload),sha256=digest(t),request=counts(request),returned=counts(res),operations=dict(storage(t.encode())[-1]),modes={})
        for mode in MODES:
            v=preview(t.encode(),mode)
            hit=v+evidence(i,recovered)
            rec["modes"][mode]=dict(view=counts(v),served=counts(hit),total=counts(INTRO+hit+quiz(i)))
        results.append(rec)
    # Screen modes on the first eight workloads. Keep two auditable representations.
    def rank(m):
        return max(sum(r['modes'][m]['served'][j] for r in results[:8]) for j in range(4))
    order=sorted(MODES,key=rank)
    print([(m,rank(m)) for m in order])
    (D/"screen.json").write_text(json.dumps(results,indent=1)+"\n")
    for i in range(1,11):
        t=raw(i)
        v=preview(t.encode(),order[0])
        put(i,"view",v)
        put(i,"fold",v+evidence(i,t))
        put(i,"second",preview(t.encode(),order[1])+evidence(i,t))
        put(i,"recent",recent(t,counts(v)[0]))
        baseline(i,"toon")
    print("winner",order[0],"runner-up",order[1],flush=True)
def match(i):
    prose=body(i,"summary")
    v=body(i,"view")
    n=min(counts(v)[0],counts(prose)[0])
    # Keep untrimmed model output; use the same upper bound as the competing view.
    short=budget(prose,n)
    put(i,"plain",short)
    put(i,"plain-find",short+evidence(i,raw(i)))
    put(i,"same",budget(v,n)+evidence(i,raw(i)))
def metrics(arms):
    out={}
    for arm in arms:
        rows=[]
        for i in range(1,11):
            s=body(i,arm)
            row=dict(case=i,digest=digest(s),context=counts(s),input=counts(task(i,arm)),scores={})
            for m in MODELS:
                if filename(m,i,arm).exists():row["scores"][m]=score(m,i,arm)
            rows.append(row)
        out[arm]=rows
        print(arm,tuple(map(sum,zip(*(r["context"] for r in rows)))),[sum(r["scores"].get(m,{}).get("hits",0) for r in rows) for m in MODELS],flush=True)
    (D/"comparison.json").write_text(json.dumps(out,indent=1)+"\n")
if __name__=="__main__":
    if sys.argv[1]=="screen":designs()
    elif sys.argv[1]=="match":
        for i in range(1,11):match(i)
    else:metrics(sys.argv[1:])
