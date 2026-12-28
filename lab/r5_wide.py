"""Independent development selectors. Only old cases and answers enter this program."""
from r5_dev import *
from wjnfocus import COMMAND,shape
from collections import Counter,defaultdict
import re,math,zlib,difflib,statistics
WIDE="pack prose links extreme patch surprise cover sieve".split()
WD=Path("round5/race")

def blocks(lines):
    starts=sorted({0,len(lines)}|{j for j,l in enumerate(lines) if COMMAND.match(l)})
    return [list(range(a,b)) for a,b in zip(starts,starts[1:])]

def choices(mode,L,query):
    B=blocks(L)
    if mode=="pack":
        # Maximize the number of complete transactions.
        yield from sorted(B,key=lambda b:sum(len(L[j]) for j in b))
    elif mode=="prose":
        # Only paragraphs with sentence structure. Ignore command boundaries.
        for j,s in enumerate(L):
            if re.search(r"[.!?]\s*$",s) and len(s.split())>=5 and sum(c.isalpha() for c in s)>.54*len(s):
                yield [j]
    elif mode=="links":
        # Build a bipartite graph of name references. Rank by two steps
        # from entities in the work order, query and most recent command.
        def entities(s):
            return set(re.findall(r"\b(?:[A-Z][a-z]+\w*|[A-Z][A-Z0-9_-]+|[a-z]+\d[\w.-]*)\b",s))
        refs=[entities(s) for s in L]
        freq=Counter(t for row in refs for t in row)
        frontier=entities(query+"\n"+L[0]+"\n"+"\n".join(L[j] for j in B[-1]))
        for _ in range(2):
            hits=[j for j,t in enumerate(refs) if any(freq[x]<=20 for x in t&frontier)]
            for j in hits:yield [j]
            frontier={x for j in hits for x in refs[j]}
    elif mode=="extreme":
        # Outlying values within each numeric column, median and MAD.
        for b in B:
            cols=defaultdict(list)
            for j in b:
                for k,v in enumerate(re.findall(r"[-+]?\d+(?:\.\d+)?",L[j])):
                    cols[k].append((j,float(v)))
            for col in cols.values():
                med=statistics.median(v for j,v in col)
                spread=statistics.median(abs(v-med) for j,v in col)
                for j,v in col:
                    if len(col)<6 or abs(v-med)>4*spread:yield [j]
    elif mode=="patch":
        # Compare successive runs of the same executable and operation.
        previous={}
        edits=[]
        for b in B:
            key=tuple(L[b[0]].split()[:3])
            if key in previous:
                before=previous[key]
                diff=difflib.SequenceMatcher(None,[L[j] for j in before],[L[j] for j in b])
                for tag,lo,hi,x,y in diff.get_opcodes():
                    if tag!="equal":edits.append(b[max(x-1,0):y+1])
            previous[key]=b
        yield from edits
        for b in reversed(list(previous.values())):yield b
    elif mode=="surprise":
        # Marginal DEFLATE length with a rolling source dictionary.
        stream=zlib.compressobj(3)
        scores=[]
        for j,l in enumerate(L):
            data=(l+"\n").encode()
            size=len(stream.compress(data)+stream.flush(zlib.Z_SYNC_FLUSH))
            scores.append(((size-6)/math.sqrt(len(data)),j))
        for _,j in sorted(scores,reverse=True):yield [j]
    elif mode=="cover":
        # Greedy set cover of question bigrams, unigrams and uncommon terms.
        def terms(s):
            t=list(words(s))
            return set(t)|set(zip(t,t[1:]))
        remaining=terms(query)
        sets=[terms(s)&remaining for s in L]
        freq=Counter(t for row in sets for t in row)
        while remaining:
            gains=[sum(sorted(1/freq[t]**.5 for t in row&remaining))/max(10,len(L[j]))**.25
                   for j,row in enumerate(sets)]
            j=max(range(len(L)),key=gains.__getitem__)
            if gains[j]<=0:break
            remaining-=sets[j]
            yield [j]
    elif mode=="sieve":
        # Drop only high-volume repeated frames. The order of the remaining
        # evidence is independent of the question and no length cap applies.
        for b in B:
            keys=[shape(L[j]) for j in b]
            count=Counter(keys)
            for j,k in zip(b,keys):
                if count[k]<6:yield [j]
    else:raise ValueError(mode)

def wide(group,i,mode):
    raw,qs=job(group,i)
    L=raw.splitlines()
    task="\n".join(q["q"] for q in qs)
    selected={j for j,l in enumerate(L) if PROTECT.search(l)}
    for j,l in enumerate(L[1:],1):
        if j-1 in selected and l.strip() and (l[0].isspace() or L[j-1].rstrip().endswith(":")):selected.add(j)
    room=.087*len(raw.encode())
    for chunk in choices(mode,L,task):
        novel=set(chunk)-selected
        cost=sum(len(L[j].encode())+1 for j in novel)
        if cost<=room or mode=="sieve":
            selected.update(novel)
            room-=cost
    out=["SHORTENED. Gaps show omitted records. Inspect the original for missing evidence."]
    prev=-1
    for j in sorted(selected):
        if j!=prev+1 or not j:out.append(f"[L{j+1}]")
        out.append(L[j])
        prev=j
    return "\n".join(out)+"\n"

def race():
    from counters import counter
    count=counter("o200k_base")
    score={}
    for g in ("R3","R3b","R4"):
        for m in WIDE:
            tok=hit=den=0
            for i in range(1,11):
                r,qs=job(g,i)
                text=wide(g,i,m)
                tok+=count(text)
                vocab=set(words(text))
                src=set(words(r))
                for q in qs:
                    gold=(set(words(q["answer"]))-set(words(q["q"])))&src
                    hit+=len(gold&vocab)
                    den+=len(gold)
            print(g,m,tok,hit,den,flush=True)
            score.setdefault(g,{})[m]=[tok,hit,den]
    put(WD/"metrics.json",encode(score))

if __name__=="__main__":race()
