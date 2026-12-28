"""30-turn dispatch board sessions. Same updates and sender reads for all formats."""
from functools import lru_cache
from collections import Counter
import random,json,re,sys
from delta import changes,check,snapshot,receive,NeedSnapshot
from render import allrows,legend,B,BASE,DESIGNS,read,group
from counters import counts,NAMES

NOTE="= snapshot [active slots, dictionary]. + parent CRC32 [removed slots, changed slots, new bodies]. On mismatch request FULL.\n"
@lru_cache(maxsize=6000)
def size(s):return counts(s)
def add(*xs):return tuple(map(sum,zip(*xs)))
def trace(seed):
    # Shift handovers on independent desks. A case can return after going off duty.
    deck=list(range(30))
    rng=random.Random(704+seed)
    rng.shuffle(deck)
    live={str(j):v for j,v in enumerate(deck[:19])}
    yield dict(live)
    for i in range(29):
        key=str((i*7)%19)
        if i in (5,17,25):
            del live[key]
        elif i in (6,18,26):
            live[str(((i-1)*7)%19)]=rng.choice(sorted(set(deck)-set(live.values())))
        else:
            live[key]=rng.choice(sorted(set(deck)-set(live.values())))
        yield dict(live)
def indexed(documents,states,retain=True):
    bank={}
    for live in states:
        active={}
        for k,j in sorted(live.items()):
            ref=str(j) if retain else k
            active[k]=ref
            bank[ref]=documents[j]
        yield [active,bank.copy()]
def plain(documents,live):
    return "\n".join(k+" "+documents[j] for k,j in sorted(live.items()))
def observations(states,english):
    result=[size(plain(english,states[0]))]
    for before,after in zip(states,states[1:]):
        text="\n".join(["-"+k for k in sorted(set(before)-set(after))]+[k+" "+english[v] for k,v in after.items() if before.get(k)!=v])
        result.append(size(text))
    return add(*result)
def fullcost(documents,states):
    return add(*(size(plain(documents,s)) for s in states))
def transport(docs,states,retain=True,drop=False):
    reads=[]
    prev=peer=None
    for i,state in enumerate(indexed(docs,states,retain)):
        frame=changes(prev,state) if prev else snapshot(state)
        if drop and i==15:peer=None
        reads.append(size(frame))
        try:peer=receive(peer,frame)
        except NeedSnapshot:
            if not drop or i!=15:raise
            frame=snapshot(state)
            reads.extend([size("FULL"),size(frame)])
            peer=receive(None,frame)
        assert peer==state
        assert {k:peer[1][v] for k,v in peer[0].items()}=={k:docs[v] for k,v in states[i].items()}
        prev=state
    return add(*reads)

def refs(rows):
    # Local word IDs only where fully charged definitions are economical.
    out=[]
    for row in rows:
        terms=Counter(re.findall(r"\b[A-Z][a-z]{3,}\b",row))
        defs=[]
        for name,num in terms.most_common():
            if num<3:continue
            token="$"+str(len(defs))
            v=re.sub(r"\b"+name+r"\b",token,row)
            decl=token+"="+name+";"
            if max(size(decl+v))<max(size(row)):
                defs.append(decl);row=v
        out.append("".join(defs)+row)
    return out

def run(modes,extra=False):
    english=allrows("english")
    traces=[list(trace(i)) for i in range(10)]
    common=[observations(t,english) for t in traces]
    paths=B/"sessions.json"
    result=json.loads(paths.read_text()) if paths.exists() else {}
    result["sender"]=common
    result["initial"]=[size(plain(english,t[0])) for t in traces]
    assert all(3000<=c<=15000 for x in result["initial"] for c in x)
    for mode in modes:
        if mode in ("names","verbal","dedup","repeated"):
            docs=allrows("ascii")
            if mode=="names":docs=refs(docs)
            if mode=="verbal":
                from render import ROLES
                docs=[";".join(ROLES[t[0]]+" "+t[1:].replace("=>"," then ").replace(">="," at least ").replace("<="," at most ").replace(" & "," and ") for t in s.split(";")) for s in docs]
            if mode=="repeated":
                docs=[s+";"+";".join(t for t in s.split(";") if t[0] in "XML") for s in docs]
            if mode=="dedup":
                docs=[";".join(dict.fromkeys((s+";"+";".join(t for t in s.split(";") if t[0] in "XML")).strip(";").split(";"))) for s in docs]
                assert docs==allrows("ascii")
            info="Explicit role words; semicolon separates claims.\n" if mode=="verbal" else legend("ascii")
            if mode=="names":info+="$i=name declares a name.\n"
        else:docs=allrows(mode);info=legend(mode)
        total={}
        methods=["indexed","delta"]
        if extra or mode in ("english","ultra","wenyan-ultra","json","toon","ascii","chinese","mixed","names","slots","verbal","repeated","dedup"):
            methods+=["full"]
        if mode in ("english","slots","mixed"):methods+=["recover"]
        for method in methods:
            pre=size(info+("" if method=="full" else NOTE))
            received=[(fullcost(docs,t) if method=="full" else transport(docs,t,method!="delta",method=="recover")) for t in traces]
            total[method]=[add(a,b,pre,pre) for a,b in zip(received,common)]
        result[mode]=total
        paths.write_text(json.dumps(result,indent=1)+"\n")
        print(mode, {k:add(*v)[0] for k,v in total.items()},flush=True)
if __name__=="__main__":run(sys.argv[1:] or BASE+DESIGNS+["names","verbal","repeated","dedup"])
