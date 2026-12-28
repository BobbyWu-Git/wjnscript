"""Rebuild the sixth experiment with saved responses only. --count loads public tokenizers."""
from r6_read import *
from counters import NAMES,counts
from replay_round5 import credits
import sys,statistics

def repetition(s):
    words=re.findall(r"\w+",s.casefold())
    seq=[tuple(words[j:j+12]) for j in range(len(words)-11)]
    return round(1-len(set(seq))/max(1,len(seq)),5)
def inspect_case(i,record):
    meta=get(ROOT/"histories"/f"{i:02}.json")
    raw=history(i)
    assert sha(raw)==meta["raw"] and sha(encode(keys(i)))==meta["key"]
    assert inputs(i)[1]==keys(i)
    assert compose(i,meta["scale"],i<=5)==(raw,meta["bulk_bytes"])
    assert unfold(fold(raw.encode()))==raw.encode()
    stats={}
    visible=excerpt(i,stats)
    L=raw.splitlines()
    protected=required(L,[list(TOKEN.finditer(l)) for l in L])
    screen=Counter(visible.splitlines())
    assert not Counter(L[j] for j in protected)-screen
    assert stats.get("named",0)==stats.get("hidden",0)
    inserted=Counter(l for s in source(i)["steps"] if s.get("report") for l in s["report"]["insert"].splitlines() if l.strip())
    bodies=record["bodies"] if record else [list(counts(x)) for x in (raw,visible)]
    base=record["base"] if record else list(counts(compose(i,0,i<=5)[0]))
    total_bytes=len(raw.encode())
    fraction=sum(meta["bulk_bytes"].values())/total_bytes
    if i<=5:assert fraction<=.6 and 1-base[0]/bodies[0][0]<=.60
    return dict(topic=meta["topic"],lower=i<=5,types=[q["kind"] for q in keys(i)],scores=judge(i),
                raw_bytes=total_bytes,bulk_bytes=sum(meta["bulk_bytes"].values()),base=base,bodies=bodies,
                inserted=sum(inserted.values()),missing=sum((inserted-screen).values()),probes=stats,
                repeated12=repetition(raw))

def item(i,m,a,record):
    turns=[]
    ids=requests(i,m,a)
    for t in range(1+bool(ids)):
        doc=get(path(i,m,a,t))
        msg=extra(i,ids) if t else prompt(i,a)
        assert doc["model"]==MODELS[m] and doc["digest"]==sha(msg)
        assert doc["lookups"]==(ids if t else [])
        sizes=record["turns"][t]["sizes"] if record else [list(counts(s)) for s in (msg,doc["answer"])]
        turns.append(dict(sizes=sizes,digest=sha(doc["answer"]),usage=doc["usage"],seconds=doc["seconds"],
                        prep=doc["prep_seconds"],numbers=sorted(numbered(doc["answer"]))))
    return dict(turns=turns,ids=ids,missing=[j for j,x in enumerate(answers(i,m,a),1) if not x])

def tally(cases):
    result={}
    for m in MODELS:
        arms=result[m]={}
        for arm in ARMS:
            entries=[c[m][arm] for c in cases]
            turns=[x for e in entries for x in e["turns"]]
            usage=sum((Counter(v["usage"]) for v in turns),Counter())
            usage.setdefault("cached_input_tokens",0)
            scores=[c["scores"][m][arm] for c in cases]
            kinds={k:sum(x for c,marks in zip(cases,scores) for t,x in zip(c["types"],marks) if t==k)
                   for k in ["action","join","paraphrase","absence"]}
            seconds=[sum(t["seconds"]+t["prep"] for t in e["turns"]) for e in entries]
            arms[arm]=dict(right=sum(kinds.values()),first=sum(v[0] for v in scores),by_kind=kinds,
                tokens=list(map(sum,zip(*(s for t in turns for s in t["sizes"])))),
                extra_tokens=sum(sum(s[0] for s in t["sizes"]) for e in entries for t in e["turns"][1:]),
                usage=dict(usage),provider=usage["input_tokens"]+usage["output_tokens"],credits=credits(m,usage),
                extra_requests=len(turns)-len(entries),lookups=sum(len(e["ids"]) for e in entries),
                blank=sum(len(e["missing"]) for e in entries),
                median=round(statistics.median(seconds),3),seconds=round(sum(seconds),3),
                prep=round(sum(v["prep"] for v in turns),3))
        a,b=arms["full"],arms["audit"]
        arms["passes"]=dict(accuracy=b["right"]>=a["right"]-2,
            size=all(y*5<=x for x,y in zip(a["tokens"],b["tokens"])),provider=b["provider"]<a["provider"])
        arms["paired"]={f"{x}{y}":sum(pair==(x,y) for c in cases for pair in zip(c["scores"][m]["full"],c["scores"][m]["audit"]))
                        for x in (0,1) for y in (0,1)}
    return result
def compute(saved=None):
    check()
    cases=[]
    for i in range(1,11):
        local=saved["cases"][i-1] if saved else None
        c=inspect_case(i,local)
        for m,a in PAIRS:
            c.setdefault(m,{})[a]=item(i,m,a,local[m][a] if local else None)
        cases.append(c)
    result=tally(cases)
    passed=all(all(v["passes"].values()) for v in result.values())
    narrow=not passed and all(v["passes"]["provider"] and v["full"]["right"]-v["audit"]["right"]<=5 and
                all(y<=x*.22 for x,y in zip(v["full"]["tokens"],v["audit"]["tokens"])) for v in result.values())
    return dict(cases=cases,results=result,lower=tally(cases[:5]),higher=tally(cases[5:]),passed=passed,narrow=narrow)

def main():
    path=ROOT/"result.json"
    result=compute(None if "--count" in sys.argv else get(path))
    if "--count" in sys.argv and not path.exists():put(path,encode(result))
    assert result==get(path)
    for part in ["results","lower","higher"]:
        for m,d in result[part].items():
            print(part,m,[(d[a]["right"],d[a]["tokens"][0],d[a]["provider"],d[a]["extra_requests"]) for a in ARMS])
    print("Replay verified, 10 byte-exact recoveries.", "PASS" if result["passed"] else "NARROW MISS" if result["narrow"] else "MISS")
if __name__=="__main__":main()
