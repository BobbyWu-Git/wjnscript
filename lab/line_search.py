"""Local sweep. Compare all full-line costs and keep Ultra as a fallback everywhere."""
from render import *
from counters import counts
import json,sys
from collections import Counter
NAMES2=["rU"+x for x in ("slots","entity","math","local","poly","plain","event","decision")]
def numbers(s):
    # Do not lose any decimal token including hour/minute components or duplicated evidence.
    return Counter(re.findall(r"\d+",s))
def ok(a,b):
    return numbers(a)==numbers(b) and not re.search(r"[\n\r]",b)
@functools.lru_cache(None)
def price(s):return counts(s)
def improve(x,y):
    return max(price(y))<max(price(x))
def variants():
    ultra=allrows("ultra")
    arrays=[allrows(m) for m in NAMES2]
    def calc(label,rows):
        write(label,rows)
        print(label,summary(label),counts("\n".join(rows[:20])),counts("\n".join(rows[20:])),sum(x!=y for x,y in zip(rows,ultra)))
    data=[]
    for j,col in enumerate(zip(ultra,*arrays)):
        orig=col[0]
        valid=[orig]+[t if ok(orig,t) and improve(orig,t) else orig for t in col[1:]]
        data.append(valid)
    for i,m in enumerate(NAMES2):
        calc("cut"+str(i),[row[i+1] for row in data])
    cost_table=[[price(s) for s in row] for row in data]
    (B/"combinations.json").write_text(json.dumps(cost_table))
    calc("front",[min(r,key=lambda s:(max(price(s)),sum(price(s)))) for r in data])
    return data

def solve(cols,policy,order,profile):
    target=profile
    candidates=[list(dict.fromkeys(x)) for x in cols]
    base=[v[0] for v in candidates]
    def rank(lines):
        vals=price("\n".join(lines))
        return (max(vals) if target<0 else vals[target],sum(vals))
    if policy=="local":
        return [min(x,key=lambda t:(max(price(t)),sum(price(t)))) for x in candidates]
    if policy=="strict":
        candidates=[[x[0]]+[s for s in x[1:] if all(a<b for a,b in zip(price(s),price(x[0])))] for x in candidates]
    choices=[0]*len(base)
    # Tokenize complete lines. Do a whole-corpus check after all substitutions.
    vals=[list(price(s+"\n" if i!=len(base)-1 else s)) for i,s in enumerate(base)]
    total=list(map(sum,zip(*vals)))
    for _ in range(3):
        changed=False
        for j in order:
            def objective(s):
                v=price(s+"\n" if j!=len(base)-1 else s)
                t=[x+y-z for x,y,z in zip(total,v,vals[j])]
                if policy=="minsum":return sum(t),max(t)
                if policy=="relative":return max(x/y for x,y in zip(t,(5180,5225,5615,5311))),sum(t)
                return (max(t) if target<0 else t[target],sum(t))
            best=min(range(len(candidates[j])),key=lambda k:objective(candidates[j][k]))
            if choices[j]!=best:
                choices[j]=best
                v=price(candidates[j][best]+"\n" if j!=len(base)-1 else candidates[j][best])
                total=[x+y-z for x,y,z in zip(total,v,vals[j])]
                vals[j]=list(v);changed=True
        if not changed:break
    return [x[i] for x,i in zip(candidates,choices)]
if __name__=="__main__":
    variants()
