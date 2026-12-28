"""Repeatable profile. Includes retrieval and comparison costs by record type."""
import statistics,sys,json,time,random
from context_bench import *
from wjnfold import *
def distribution():
    summary=[]
    def category(kind,title,ls):
        if title.startswith("$ cat profiles"):return "config"
        if "runner wait" in title:return "repeated"
        return kind
    for i in range(1,11):
        text=raw(i);chunks=list(blocks(text))
        v=preview(text.encode())
        labels={j:category(kind,cmd,ls) for j,cmd,_,ls,kind in chunks}
        view_cost=collections.Counter()
        retrieval_cost=collections.Counter()
        def allocate(target,doc):
            current="overhead"
            for line in doc.splitlines(True):
                key=re.match(r"^@(\d+)(?=[: ])",line)
                if key:current=labels[int(key[1])]
                target[current]+=counter("o200k_base")(line)
        allocate(view_cost,v)
        q,res=lookup(i,text)
        allocate(retrieval_cost,res)
        retrieval_cost["overhead"]+=counts(q)[0]
        original=collections.Counter()
        seen=set()
        for j,cmd,_,ls,kind in chunks:
            original[labels[j]]+=counts("".join(ls))[0]
            seen.add(cmd)
        original["overhead"]=0
        summary.append({k:[a[k] for a in (original,view_cost,retrieval_cost)] for k in sorted(original)})
    return summary
def benchmarks():
    result=[];docs=[raw(i).encode() for i in range(1,11)]
    for k in range(9):
        rows=[]
        for i in (range(10) if k%2 else reversed(range(10))):
            b=docs[i]
            start=time.perf_counter()
            payload=fold(b)
            view=preview(b)
            end=time.perf_counter()
            restored=unfold(payload)
            done=time.perf_counter()
            assert restored==b
            rows.append(dict(case=i+1,build_view_ms=round(1000*(end-start),3),unfold_ms=round(1000*(done-end),3)))
        if k:result.append(rows)
    return result
if __name__=="__main__":
    stats=distribution()
    ticks=benchmarks()
    for k in sorted(set().union(*(s.keys() for s in stats))):
        a,b,c=map(sum,zip(*(s.get(k,(0,0,0)) for s in stats)))
        print(k,a,b,c,round(100*(1-(b+c)/a),1) if a else None)
    for metric in ["build_view_ms","unfold_ms"]:
        vals=[z[metric] for r in ticks for z in r]
        print(metric,"median",statistics.median(vals),"max",max(vals))
    (D/"profile.json").write_text(json.dumps(dict(categories=stats,timings=ticks),indent=1)+"\n")
