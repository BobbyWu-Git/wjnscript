"""Search only inside Caveman Ultra. No inferred facts, tags or out of band dictionary."""
from joint import *
from collections import defaultdict
import sys,math,random
from ablate import sentences
from functools import lru_cache
LABELS=["words","phrases","digits","units","logic","verbs","greedy","joint"]
NUM=dict(zip("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split(),map(str,range(21))))
UNITS=dict(zip("minutes minute seconds second hours hour meters metres kilograms degrees centimeters kilometers liters millimeters millimetres".split(),"min min s s h h m m kg ° cm km L mm mm".split()))
FIX={"identical":"equal","before":"pre","after":"post","maximum":"max","minimum":"min","additional":"extra","photographs":"photos","immediately":"now","approximately":"about","remaining":"left","unavailable":"absent","required":"needed","previous":"prior","without":"sans","confirmed":"verified","both":"both","original":"orig","including":"incl","requires":"needs","cannot":"can't","immediately after":"just after","at least":">=","at most":"<=","greater than":">","less than":"<","more than":">","equal to":"=","throughout":"throughout","only after":"only after","otherwise":"else","and":"&","or":"or","versus":"vs","until":"until","per":"per","overlap":"overlap","because":"since","however":"but","all":"all","first":"first","no more than":"<=","no fewer than":">="}
@lru_cache(maxsize=50000)
def measure(s):return counts(s)

def options(text,admitted):
    found=defaultdict(set)
    span=Counter()
    for line in text:
        for w in re.findall(r"\b[A-Za-z]+\b",line):span[w]+=1
        for n in (2,3,4,5):
            for p in re.findall(r"(?=\b([A-Za-z]+(?: [A-Za-z]+){"+str(n-1)+r"})\b)",line):span[p]+=1
    # Count a no-op when the language map contains no suitable alternative.
    spans={w:n for w,n in span.items() if " " not in w or n>=2}
    raw=json.loads((B/"candidates.json").read_text(encoding="utf8"))
    for w in list(spans)+list(FIX):
        if w.lower() in raw:
            alternatives=raw[w.lower()].split("|")[:-1]
            if w[0].islower():
                for c in alternatives:
                    if c!=w:found[w].add(c)
        if w.lower() in FIX and FIX[w.lower()]!=w:found[w].add(FIX[w.lower()])
        if w.lower() in NUM:found[w].add(NUM[w.lower()])
        if w in UNITS:found[w].add(UNITS[w])
    index=defaultdict(list)
    entries=[]
    costs={}
    for w in sorted(set(found)|set(spans)):
        p=re.compile(r"(?<!\w)"+re.escape(w)+r"(?!\w)")
        ids=[j for j,t in enumerate(text) if p.search(t)]
        if not ids:continue
        for c in sorted(found[w]):
            diffs=[]
            for j in ids:
                original=measure(text[j])
                changed=measure(p.sub(lambda _:c,text[j]))
                diffs.append(max(original)-max(changed))
            trusted=(admitted.get(w)==c and w in {"identical","verified","at least","at most","minimum","maximum","before","after"}) or FIX.get(w.lower())==c or NUM.get(w.lower())==c or UNITS.get(w)==c
            if min(diffs)>0 and trusted:
                family=("digits" if w.lower() in NUM else "units" if w in UNITS else "phrases" if " " in w else "logic" if c in ("&","else","pre","post","since") else "verbs" if w.endswith(("ed","s","ing")) else "words")
                entries.append((sum(diffs),w,c,ids,family))
            costs[w,c]=(min(diffs),sum(diffs),len(ids),trusted)
    with (B/"ultra-search.csv").open("w",encoding="utf8",newline="") as f:
        q=csv.writer(f,lineterminator="\n")
        q.writerow(["span","uses","mapped","tested","all contexts strictly cheaper","meaning guard passed and cheaper"])
        for w,n in sorted(spans.items()):
            q.writerow([w,n,int(w.lower() in raw),len(found[w]),sum(costs[w,c][0]>0 for c in found[w]),sum(costs[w,c][0]>0 and costs[w,c][3] for c in found[w])])
    return sorted(entries,reverse=True)

def build():
    rows=allrows("ultra")
    entries=options(rows,vocab()[-1])
    print("strictly saving retained candidate pairs",[(w,c,g) for g,w,c,_,_ in entries])
    def apply(choice):
        current=rows.copy()
        lex={}
        for gain,w,c,ids,k in choice:
            if w in lex or c in lex.values():continue
            reg=re.compile(r"(?<!\w)"+re.escape(w)+r"(?!\w)")
            updates={j:reg.sub(lambda _:c,current[j]) for j in ids}
            if not all(max(measure(t))<max(measure(current[j])) for j,t in updates.items()):continue
            for j,t in updates.items():current[j]=t
            lex[w]=c
        return current,lex
    designs={}
    for k in LABELS[:6]:
        designs[k]=apply([e for e in entries if e[-1]==k])
    designs["greedy"]=apply(entries)
    rng=random.Random(385)
    choices=[]
    for trial in range(64):
        if trial:rng.shuffle(entries)
        texts,lex=apply(entries)
        v=counts("\n".join(texts))
        choices.append((max(v),sum(v),trial,v,texts,lex))
    _,_,_,_,texts,lex=min(choices)
    designs["joint"]=texts,lex
    (B/"orders.json").write_text(json.dumps([dict(order=t,cost=v) for _,_,t,v,_,_ in choices]))
    (B/"rules.json").write_text(json.dumps({k:l for k,(r,l) in designs.items()},indent=2,ensure_ascii=False),encoding="utf8")
    for k,(r,l) in designs.items():
        write("u"+k,r)
        print(k,len(l),summary("u"+k))
if __name__=="__main__":build()
