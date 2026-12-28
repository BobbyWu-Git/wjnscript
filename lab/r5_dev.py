"""Known R3 and R4 sets only. Compare reading cost and gold vocabulary recall."""
from wjnfocus import focus,bm25,words,PROTECT
from pathlib import Path
from r4_read import keys,history,questions,parse,sha,put,encode,ask,PROMPT
import json,time,collections,random

D=Path("round5/dev")
MODES="full tail bm25 summary ultra edges query expand state arrival shape combined focus".split()
def read(p):return p.read_text(encoding="utf8")
def job(group,i):
    if group=="R4":return history(i),keys(i)
    base=Path("context3")/("unseen" if group=="R3b" else "")
    raw=read(base/"raw"/f"{i:02}.txt")
    qs=json.loads(read(base/"keys"/f"{i:02}.json"))
    if group=="R3":
        qs=[dict(q=q["question"],answer=q["options"][ord(q["key"])-65]) for q in qs]
    return raw,qs

def view(group,i,mode):
    raw,qs=job(group,i)
    task="\n".join(q["q"] for q in qs)
    if mode=="full":return raw
    if mode in ("summary","ultra"):
        if group=="R3":return read(Path("context3/arms")/f"{i:02}-{'caveman' if mode=='ultra' else mode}.txt")
        if group=="R3b":return ""
        return json.loads(read(D/f"{i:02}-{mode}.json"))["answer"]
    if mode in ("bm25","tail"):
        lines=raw.splitlines()
        if mode=="bm25":
            scores,_=bm25([list(words(s,False)) for s in lines],[list(words(task,False))])
            order=sorted(range(len(lines)),key=scores[0].__getitem__,reverse=True)
        else:order=reversed(range(len(lines)))
        room=len(raw.encode())*.105
        keep=[]
        for j in order:
            if mode=="bm25" and not scores[0][j]:break
            room-=len(lines[j].encode())+1
            if room<0:break
            keep.append(j)
        return "\n".join(lines[j] for j in sorted(keep))
    if mode=="arrival":
        # Each completed output is processed separately with no future context.
        return "\n".join(focus("$ "+b if j else b,"",mode) for j,b in enumerate(raw.split("\n$ ")))
    return focus(raw,task,mode)

def dev():
    from counters import counter
    count=counter("o200k_base")
    out={}
    for g in ["R3","R3b","R4"]:
        data=out[g]={}
        for mode in MODES:
            total=hits=tok=0
            for i in range(1,11):
                raw,qs=job(g,i)
                s=view(g,i,mode)
                if not s:continue
                tok+=count(s)
                vocab=set(words(s))
                src=set(words(raw))
                for q in qs:
                    gold=(set(words(q["answer"]))-set(words(q["q"])))&src
                    hits+=len(gold&vocab)
                    total+=len(gold)
            if total:
                data[mode]=[tok,hits,total]
                print(g,mode,tok,hits,total,flush=True)
    (D/"race.json").write_bytes(encode(out).encode())

if __name__=="__main__":dev()
