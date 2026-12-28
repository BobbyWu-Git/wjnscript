"""Three proposals tested under a deliberately explicit grammar. No real data."""
from r5_cases import *
from wjnfocus import PROTECT
from r4_read import MODELS,parse
from collections import defaultdict
D=ROOT/"ideas"
def fixture(extra=0):
    rows=["Warning: proof copies only.","You may print one proof. Do not distribute.",
          "Rule: PRINT if room exceeds need and stamp is yes. If either fails HOLD. Otherwise UNKNOWN."]
    for j in range(20):
        rows.append(f"job {j} need={10+j} room={30-j}")
    for k in range(2550):
        rows.append(f"job {40+k//2} "+("room=33 need=22" if k%2 else "need=22 room=33"))
    rows.extend(rows[23:23+extra])
    for j in reversed(range(20)):
        rows.append(f"job {j} room={30-j} need={10+j}")
        if j%4:rows.append(f"job {j} stamp={'yes' if j%3 else 'no'}")
    return rows
def fields(s):
    parts=s.split()
    return int(parts[1]),dict(kv.split("=") for kv in parts[2:])
def decide(d):
    if d.get("stamp")=="no":return "HOLD"
    if "room" in d and "need" in d and int(d["room"])<=int(d["need"]):return "HOLD"
    if set(d)=={"room","need","stamp"}:return "PRINT"
    return "UNKNOWN"
def evidence(alg,extra=0):
    rows=fixture(extra)
    groups=defaultdict(list)
    for pos,s in enumerate(rows[3:],3):
        j,d=fields(s)
        groups[j].append((pos,d))
    keep={0,1,2}
    for j,records in groups.items():
        if alg=="chess":
            seen=set()
            for pos,d in records:
                signature=tuple(sorted(d.items()))
                if signature not in seen:keep.add(pos)
                seen.add(signature)
        elif j<20:
            def state(r):return {k:v for _,d in r for k,v in d.items()}
            target=state(records)
            if alg=="court":
                remaining=records[:]
                for t in records:
                    if state([x for x in remaining if x!=t])==target:remaining.remove(t)
            else:
                # Exact smallest evidence set disambiguating the decision
                # under every completion of omitted fields, incl. unknown.
                import itertools
                def ok(candidate):
                    known=state(candidate)
                    domain=[[known[k]] if k in known else ["0","99"] if k in target and k!="stamp" else ["yes","no"] if k in target else [None] for k in ("need","room","stamp")]
                    return all(decide({k:v for k,v in zip(("need","room","stamp"),vs) if v is not None})==decide(target)
                               for vs in itertools.product(*domain))
                subsets=[list(c) for n in range(len(records)+1) for c in itertools.combinations(records,n)]
                remaining=min(filter(ok,subsets),key=lambda c:sum(len(rows[i]) for i,d in c))
            keep.update(pos for pos,d in remaining)
    assert all(j in keep for j,s in enumerate(rows) if PROTECT.search(s))
    return "\n".join(rows[i] for i in sorted(keep))
def test(alg,guard=None):
    msg="Fictional records, no tools. Shortened, unrelated rows omitted. Missing required fields are unknown. Apply the rule to jobs 0 to 19, inclusive. Return just a JSON array of 20 strings PRINT, HOLD or UNKNOWN in that order.\n"+evidence(alg)
    p=D/(alg+".json")
    if not p.exists():
        guard(alg)
        a,u=ask(MODELS["Sol"],msg)
        put(p,encode(dict(answer=a,usage=u,digest=sha(msg))))
    item=get(p)
    assert sha(msg)==item["digest"]
    key=["HOLD" if j>=10 or j%4 and not j%3 else "UNKNOWN" if j%4==0 else "PRINT" for j in range(20)]
    return sum(a==b for a,b in zip(parse(item["answer"]),key))
if __name__=="__main__":
    from counters import counter
    count=counter("o200k_base")
    print("Full",count("\n".join(fixture())))
    print("With repeated traffic",count("\n".join(fixture(1335))))
    for alg in ("chess","court","teaching"):
        assert evidence(alg)==evidence(alg,1335)
        print(alg,count(evidence(alg)),test(alg))
