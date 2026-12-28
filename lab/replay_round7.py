"""Count the visible exchange, CLI usage and the full coordination channel separately."""
from r7_run import *
from r7_human import grade
from replay_round5 import credits
from collections import Counter
import sys
KEYS="calls read written total fresh cached generated reasoning cli credits paste order board source prelim direct nonempty quiet words lookups asks extra_turns artifact tool start delivered startup_min startup_max visible_peer strict raw including_files seconds".split()

def entry(stage,k,arm,human,previous=None):
    run=play(stage,k,arm,record=previous)
    history=[]
    if previous is None:
        from counters import counter
        count=counter("o200k_base")
    for idx,t in enumerate(run["turns"]):
        u=t["usage"]
        if previous is None:
            style=t["style"] if t["style"] is not None else prefix(arm,stage)
            assert sha(style)==t["prefix"] and sha(style+t["body"])==t["digest"]
            t=dict(t,style=style)
            sizes={name:count(t[name]) for name in ("order","source","inbox","style","answer")}
            sizes["pre"]=sum(count(v) for v in t["pre"])
            sizes["in"]=count(style+t["body"])
            sizes["no_source"]=count(style+t["body"][:-len(t["source"])]) if t["source"] else sizes["in"]
            sizes["no_style"]=count(t["body"])
            sizes["no_files_or_style"]=count(t["body"].removesuffix(t["source"]))
        else:
            sizes=previous["turns"][idx]["sizes"]
        history.append(dict(sizes=sizes,role=t["role"],output=t["output"],usage=u,seconds=t["seconds"],
                            digest=t["digest"],prefix=t["prefix"],pre=sha(encode(t["pre"])),answer=sha(t["answer"])))
    a=Counter({x:0 for x in KEYS})
    for t,r in zip(run["turns"],history):
        s,u=r["sizes"],r["usage"]
        a["calls"]+=1
        a["read"]+=s["in"]
        a["written"]+=s["answer"]+s["pre"]
        a["prelim"]+=s["pre"]
        a["fresh"]+=u["input_tokens"]-u["cached_input_tokens"]
        a["cached"]+=u["cached_input_tokens"]
        a["generated"]+=u["output_tokens"]
        a["reasoning"]+=u["reasoning_output_tokens"]
        a["cli"]+=u["input_tokens"]+u["output_tokens"]
        a["credits"]+=credits("Sol",u)
        a["paste"]+=s["style"]
        a["source"]+=s["in"]-s["no_source"]
        a["seconds"]+=t["seconds"]
        a["start"]+=u["input_tokens"]-s["in"]
        overhead=u["input_tokens"]-s["in"]
        low=max(0,overhead-u["cached_input_tokens"])
        high=min(overhead,u["input_tokens"]-u["cached_input_tokens"])
        a["startup_min"]+=(low*50+(overhead-low)*2.5)/1000000
        a["startup_max"]+=(high*50+(overhead-high)*2.5)/1000000
        a["extra_turns"]+=int(t["role"]=="clarification")
        a["asks"]+=int(bool(re.match(r"(?i)^clarify\b",t["answer"].strip())) or "?" in t["answer"])
        if t["role"] in ("revise","build","dispatch","lead","complete"):a["artifact"]+=s["answer"]
        if t["output"]=="tool":a["tool"]+=s["answer"]
        if run["peers"]:
            output=(s["answer"] if t["output"] in ("peer","retry") else 0)+s["pre"]
            a["strict"]+=s["no_source"]+output
            a["raw"]+=s["no_files_or_style"]+output
            a["including_files"]+=s["in"]+output
            a["direct"]+=output
            a["order"]+=s["order"]
            a["board"]+=s["inbox"]
            a["visible_peer"]+=s["style"]+s["inbox"]+output
            if t["output"] in ("peer","retry"):
                silent=t["answer"].strip() in ('""','')
                a["nonempty"]+=int(not silent)
                a["quiet"]+=int(silent)
                if not silent:a["words"]+=len(t["answer"].split())
            if t["inbox"]:
                a["delivered"]+=1
                if t["role"]=="lead":a["lookups"]+=2
                elif t["role"]=="revise":a["lookups"]+=2
                elif t["role"]!="route1":a["lookups"]+=1
    a["total"]=a["read"]+a["written"]
    factual=bool(run["passed"])
    natural=human[k][arm] if run["kind"]=="human" else None
    done=(natural=="11") if natural is not None else factual
    return dict(k=k,kind=run["kind"],turns=history,counts=dict(a),key=factual,human=natural,done=done)
def roll(rows):
    s={k:sum(x["counts"][k] for x in rows) for k in KEYS}
    s.update(n=len(rows),right=sum(x["done"] for x in rows))
    return s

def build(stage,previous=None):
    human=grade("dev" if stage=="matched" else stage)
    cases=[]
    n=get(ROOT/("dev" if stage=="matched" else stage)/"seed.json")["count"]
    for k in range(n):
        source=('tools' if k%5==3 else 'dev') if stage=='matched' else stage
        cases.append({a:entry(source,k,a,human,previous["jobs"][k][a] if previous else None) for a in ARMS})
    totals={a:roll([row[a] for row in cases]) for a in ARMS}
    by_kind={t:{a:roll([row[a] for row in cases if row[a]["kind"]==t]) for a in ARMS} for t in KINDS}
    checks={}
    for a in ["talk","both"]:
        v=totals[a]
        checks[a]=dict(accuracy=v["right"]>=totals["normal"]["right"]-1,
            exchange=all(v["total"]<totals[b]["total"] for b in ARMS[:4]),
            client=all(v["cli"]<totals[b]["cli"] for b in ARMS[:4]),
            talk=10*v["strict"]<=totals["ultra"]["strict"],
            every=all(10*r[a]["counts"]["strict"]<=r["ultra"]["counts"]["strict"] for r in cases if r[a]["kind"] in KINDS[:3]),
            human=by_kind["human"][a]["right"]>=by_kind["human"]["normal"]["right"])
    return dict(jobs=cases,totals=totals,by_kind=by_kind,checks=checks)
def replay(stage,recount=False):
    p=ROOT/stage/"result.json"
    result=build(stage,None if recount else get(p))
    if recount and not p.exists():put(p,encode(result))
    assert result==get(p)
    print(stage,len(result["jobs"]),"jobs")
    for a,d in result["totals"].items():
        print(a,d["right"],d["total"],d["cli"],round(d["credits"],3),d["strict"],d["asks"])
    print(result["checks"])
if __name__=="__main__":replay(sys.argv[1],"--count" in sys.argv)
