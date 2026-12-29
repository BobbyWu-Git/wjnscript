"""Locked scoring and complete-bill accounting for local Astra calls."""
from r10_run import *
from r10_practice import practice,atlas
from replay_round5 import credits
from counters import counts,NAMES
from functools import lru_cache
from collections import Counter
ct=lru_cache(None)(counts)
def metrics(rows):
    s=Counter()
    for r in rows:
        x=r["raw"]
        u=x["usage"]
        if r["style"] is None:
            index=get(Path('round9/ultra.json'))
            assert index["sha"]==x["style"]
            if Path("scratch/SKILL.md").is_file():assert sha(intro("ultra")+r["body"])==x["prompt"]
            pref=index["counts"][0]
        else:pref=ct(r["style"])[0]
        w=ct(r["wire"]);v=ct(r["incoming"])
        s.update(wakes=1,starts=int("cumulative" not in x),style=pref,
                 written=w[0],read=v[0],deliveries=int(bool(r["incoming"])),seconds=x["seconds"],
                 input=u["input_tokens"],cached=u["cached_input_tokens"],output=u["output_tokens"],
                 credits=credits("Astra",u),cli=u["input_tokens"]+u["output_tokens"],
                 exchange=pref+ct(r["body"])[0]+sum(ct(a)[0] for a in x["answer"]))
        for k,a,b in zip(NAMES,w,v):s[k]+=a+b
    assert s["cli"]==s["input"]+s["output"] and s["written"]+s["read"]==s[NAMES[0]]
    return dict(s)

def choose():
    options=[]
    for n in [3,5,7]:
        for mode in ["direct","vector"]:
            cost=Counter();good=0;mistakes=[];mx=[0]*4
            for i in range(1,13):
                c,r=practice(i,n,mode)
                cost.update(metrics(c.turns));good+=int(r["right"])
                mx=list(map(max,mx,ct(c.turns[0]["wire"])))
                if not r["right"]:
                    mistakes.append(dict(trial=i,expected=r["expected"],filed=r["filed"]))
                    if mode=="direct":break
            options.append(dict(n=n,mode=mode,total=i,right=good,max_tokens=mx,errors=mistakes,**dict(cost)))
    eligible=[r for r in options if r["right"]==12]
    name,sz="direct",2
    if eligible:
        winner=min(eligible,key=lambda r:(-r["n"],r["cli"]))
        name,sz=winner["mode"],winner["n"]
    return dict(mode=name,width=sz,practice=options)
def score_main():
    s={};jobs=[]
    for a in ARMS:
        total=Counter()
        for i in range(1,21):
            rows,log=run("new",i,a)
            j=job("new",i)
            case=metrics(rows)
            case.update(correct=int(log["correct"]),lost=log["facts_lost"],misfiled=log["misfiled"],holds=log["missed_holds"],refused=len(log["failed"]),
                        sheets=len(j["events"]),map=int(j["has_map"]))
            total.update(case)
            jobs.append(dict(i=i,arm=a,stats=case))
        s[a]=dict(total)
    return dict(total=s,jobs=jobs,gate={a:dict(tokens=2*s[a]['cli']<=s['normal']['cli'],
        credits=2*s[a]['credits']<=s['normal']['credits'],right=s[a]['correct']>=s['normal']['correct'],
        messages=10*s[a][NAMES[0]]<=s['ultra'][NAMES[0]]) for a in ['bundle','wide']})
if __name__=="__main__":
    x=choose()
    for k in x["practice"]:print(k["n"],k["mode"],k["right"],k["total"],k["max_tokens"],k["cli"],round(k["credits"],3))
    print("choice",x['width'],x['mode'])
    write(D/"selection.json",x)
    if "score" in sys.argv:
        r=score_main()
        write(D/"new"/"counts.json",r)
        for arm,s in r["total"].items():print(arm,s["cli"],s["credits"],s["correct"],s[NAMES[0]],s["wakes"])
        print(r["gate"])
