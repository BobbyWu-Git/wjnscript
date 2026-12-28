"""Joint neighbourhood search after the recognition hurdle. Every cost uses full lines."""
from collections import Counter,defaultdict
from pathlib import Path
import itertools,csv,sys,re,json
from render import *
from recognition import results
from meanings import pool
from measure_words import LANG
def vocab():
    words=pool()
    opts=json.loads((B/"selected.json").read_text(encoding="utf8"))
    recognized=results()
    raw=json.loads((B/"candidates.json").read_text(encoding="utf8"))
    # Both original and selected form are available, but only use alternatives read by all.
    admitted={w:x["sign"] for w,x in opts.items() if all(recognized[w].values()) and x["one"] and x["sign"]!=w}
    return words,opts,recognized,raw,admitted
def classify(w,k):
    if " " in w:return "phrases"
    if w in "zero one two three four five six seven eight nine ten twelve thirty first last".split() or k=="number":return "numbers"
    if w in "east west north south ridge cedar harbor summit valley blue gold copper ash west flint".split() or k=="name":return "names"
    return {"verb":"verbs","relation":"relations","state":"states","function":"small words"}.get(k,"other nouns")
def chart():
    words,opts,ok,raw,admitted=vocab()
    out=defaultdict(list)
    with (B/"understanding.csv").open("w",encoding="utf8",newline="") as f:
        table=csv.writer(f,lineterminator="\n")
        table.writerow(["meaning","kind","candidate","source","one token on all","Sol","Astra","Haiku","retained"])
        for w in words:
            x=opts[w]; group=classify(w,raw[w].split("|")[-1])
            out[group].append(w)
            table.writerow([w,group,x["sign"],x["lang"],x["one"],*ok[w].values(),admitted.get(w,w)])
    report=["| Use | Tested | One token and recognized by all | Best recognized alternatives to English |","|---|---:|---:|---|"]
    for k,t in sorted(out.items()):
        viable=[w for w in t if opts[w]["one"] and all(ok[w].values())]
        kinds=Counter(opts[w]["lang"] for w in viable if w in admitted)
        report.append(f"| {k} | {len(t)} | {len(viable)} | "+(", ".join(f"{l} {n}" for l,n in kinds.most_common()) or "none")+" |")
    print("\n".join(report))
    (B/"map.md").write_text("\n".join(report)+"\n",encoding="utf8")
    return admitted

def spans(line,allowed):
    pattern=re.compile(r"(?<!\w)(?:"+"|".join(re.escape(t) for t in sorted(allowed,key=lambda s:-len(s)))+r")(?!\w)")
    return [(m.start(),m.end(),m.group(0)) for m in pattern.finditer(line)]
def replace(line,index,chosen):
    for a,b,w in reversed(index):
        if w in chosen:line=line[:a]+chosen[w]+line[b:]
    return line
def solve(lines,allowed,engine=-1,order=0):
    # Optimize 1 spelling/meaning globally. Try pairs jointly to catch cross-boundary merges.
    by=defaultdict(set);sites=[]
    for j,line in enumerate(lines):
        hits=spans(line,allowed)
        sites.append(hits)
        for a,b,w in hits:by[w].add(j)
    current=[list(counts(s+"\n")) for s in lines]
    total=list(map(sum,zip(*current)))
    chosen={}
    def rank(t):return ((max(t) if engine<0 else t[engine]),sum(t))
    words=sorted(by,key=lambda w:(-len(by[w]),w))
    if order==1:words.reverse()
    if order==2:words.sort(key=lambda w:-len(w))
    if order==3:words.sort(key=lambda w:allowed[w])
    adjacent=set()
    for hits in sites:
        for p,q in zip(hits,hits[1:]):
            if q[0]-p[1]<6 and p[2]!=q[2]:adjacent.add(tuple(sorted((p[2],q[2]))))
    keys=[(w,) for w in words]+sorted(adjacent)
    for _ in range(4):
        changed=False
        for pair in keys:
            affected=set().union(*(by[w] for w in pair))
            best=rank(total)
            new=None
            for bits in itertools.product([False,True],repeat=len(pair)):
                cand=chosen.copy()
                for bit,w in zip(bits,pair):
                    if bit:cand[w]=allowed[w]
                    else:cand.pop(w,None)
                if cand==chosen:continue
                costs={j:counts(replace(lines[j],sites[j],cand)+"\n") for j in sorted(affected)}
                t=[total[k]+sum(costs[j][k]-current[j][k] for j in costs) for k in range(4)]
                if rank(t)<best:best=rank(t);new=cand,t,costs
            if new:
                chosen,total,costs=new;changed=True
                for j,v in costs.items():current[j]=list(v)
        if not changed:break
    texts=[replace(s,hits,chosen) for s,hits in zip(lines,sites)]
    return chosen,texts,counts("\n".join(texts))
def study():
    good=chart()
    lines=allrows("english")
    out={}
    for i,m in enumerate(("general",*NAMES)):
        lex,rows,n=solve(lines,good,i-1)
        out[m]={"dictionary":lex,"tokens":n}
        print(m,len(lex),n)
    (B/"tuning.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
if __name__=="__main__":study()
