"""Replay receipt arithmetic. Install the four counters to audit the token boundaries."""
from r9_run import *
from counters import NAMES,counts
from replay_round5 import credits
from functools import lru_cache
from collections import Counter
ct=lru_cache(None)(counts)
def score(stage,i,arm,measure=False):
    rows,l=run(stage,i,arm)
    values=Counter(done=int(l["correct"]),lost=l["facts_lost"],misfiled=l["misfiled"],holds=l["missed_holds"],
                   wakes=len(rows),register_lost=l["register_lost"],refused=len(l["failed"]))
    history={}
    sizes=[]
    for r in rows:
        x=r["raw"];u=x["usage"]
        assert x["prompt"]==x["digest"]
        if u is None:
            assert stage=="dev" and i==11 and (arm,r["tag"]) in (("bundle","file1"),("brief","hold0")) and x["interrupted"]
            values["missing_usage"]+=1
        else:assert u["cache_write_input_tokens"]==0
        role=re.match("[a-z]+",r["tag"])[0]
        if "cumulative" in x:
            if u:assert x["cumulative"]=={k:v+history[role][k] for k,v in u.items()}
        else:
            assert role not in history
            history[role]=u
            values["starts"]+=1
        if not u:
            u=dict.fromkeys(("input_tokens","output_tokens","cached_input_tokens"),0)
        values.update(cli=u["input_tokens"]+u["output_tokens"],input=u["input_tokens"],
                      cached=u["cached_input_tokens"],output=u["output_tokens"],seconds=x["seconds"],
                      credits=credits("Sol",u),deliveries=int(bool(r["incoming"])),asked=int("?" in r["wire"]))
        if r["prefix"] is None:
            spec=get(D/"ultra.json")
            assert x["instruction"]==spec["sha"]
            if measure:
                assert sha(intro("ultra")+r["body"])==x["digest"]
                assert list(ct(intro("ultra")))==spec["counts"]
            ins=spec["counts"]
        else:ins=ct(r["prefix"])
        # Local bin answers and the local register stay at the producing desk.
        # Count invalid attempted review transmissions, even if refused.
        w=ct(r["wire"]);read=ct(r["incoming"])
        sizes.append(dict(turn=r["tag"],written=w,read=read,style=ins))
        values.update(written=w[0],read=read[0],instructions=ins[0],
                      exchange=ins[0]+ct(r["body"])[0]+sum(ct(z)[0] for z in [x["answer"],*x["pre"]]))
        for name,a,b in zip(NAMES,w,read):values[name]+=a+b
    assert values["cli"]==values["output"]+values["input"]
    assert values["written"]+values["read"]==values[NAMES[0]]
    return dict(job=i,arm=arm,stats=dict(values),sizes=sizes)
def finite(stage,n):
    assert all(ct(s)==(1,1,1,1) for s in book(2))
    cases=[];totals=Counter()
    for i in range(1,n+1):
        j=job(stage,i);events=j["events"]
        ops=list(schedule(events,closed=stage=='new'))
        windows=[x for x in ops if x[0]=="review"]
        notes=[x for x in ops if x[0]=="hold"]
        first=min([5]+[x[1] for x in notes])
        b=1+int(events[1]["at"]>first)
        assert b==len(windows)
        assert all(events[k]["at"]<=tick<=events[k]["at"]+5 for _,tick,idx,_ in windows for k in idx)
        notices_count=[0]*4
        for _,tick,idx,s in notes:
            assert tick==events[idx[0]]["at"]
            notices_count=[a+y for a,y in zip(notices_count,ct(s))]
        seen=set()
        for world in itertools.product((0,1),repeat=4):
            codes=[];files=""
            for _,_,idx,_ in windows:
                nums=[world[2*h+k] for h in idx for k in (0,1)]
                code=chr(65+int("".join(map(str,nums)),2))
                names,_=decode([events[k]["pairs"] for k in idx],code)
                for k,x in enumerate(names):
                    a=idx[k//2];r=k%2
                    bit=events[a]["pairs"][r].index(x)
                    assert bit==world[2*a+r]
                    files+=j["records"][a]["mapping"][r][bit]
                codes.append(code)
            seen.add(files)
            doc=receipt(events,codes,closed=stage=='new')
            assert doc["alerts"]==[x[-1] for x in notes]
            assert all(report(e["stats"]) in "\n".join(doc["sections"]) for e in events)
            assert all(localcheck(e).split()==list(map(str,target_values(e))) for e in events)
        assert len(seen)==16
        cases.append(dict(job=i,batches=b,notices=notices_count,ticks=[x[1] for x in windows],worlds=len(seen)))
        for name,g in zip(NAMES,notices_count):totals[name]+=2*b+g
        totals.update(batches=b,worlds=len(seen),G=notices_count[0])
    return dict(total=dict(totals),cases=cases,digits=ct("123"))
def summarize(stage,measure=False):
    n=12 if stage=="dev" else 20
    arms=ARMS
    data=[];sums={}
    for a in arms:
        acc=Counter()
        for i in range(1,n+1):
            t=score(stage,i,a,measure)
            data.append(t);acc.update(t["stats"])
        sums[a]=dict(acc)
    f=finite(stage,n)
    normal=sums["normal"];u=sums["ultra"];v=sums["bundle"]
    bar=dict(tokens=2*v["cli"]<=normal["cli"],credits=2*v["credits"]<=normal["credits"],
             messages=10*v[NAMES[0]]<=u[NAMES[0]],correct=v["done"]>=normal["done"])
    if stage=='dev':bar={}
    return dict(total=sums,bar=bar,finite=f,jobs=data)
if __name__=="__main__":
    for stage in sys.argv[1:]:
        res=summarize(stage,Path("scratch/SKILL.md").exists())
        out=D/stage/"counts.json"
        if not out.exists():write(out,res)
        assert get(out)==json.loads(json.dumps(res))
        for a,s in res["total"].items():
            print(stage,a,*[s[k] for k in ("cli","credits","o200k_base","done","lost","misfiled","wakes")])
        print(res["bar"],res["finite"]["total"])
