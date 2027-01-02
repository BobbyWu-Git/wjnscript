"""Factorial practice-only search of receiver representations. No invocation of remote models."""
from r11_lang import *
from collections import Counter
import csv,itertools,io
from r8_report import save
SWITCH=["scope common premise","local names","units","repeat phrases","indicate prior line","role inflection","merge punctuation","predicted boilerplate","event order"]
def transforms(j):
    words=lambda s:re.findall(r"[A-Za-z][A-Za-z_-]{2,}",s)
    bodies=[body(m) for m in j["messages"]]
    # The idea can save only on later uses, so include the definition in the first use.
    freq=Counter(x for b in bodies for x in words(b) if len(x)>6)
    pairs=Counter()
    for b in bodies:
        w=words(b);pairs.update(" ".join(w[i:i+2]) for i in range(len(w)-1))
    names=[k for k,n in freq.most_common(5) if n>=3]
    phrases=[k for k,n in pairs.most_common(5) if n>=3]
    prior=words(j['prior'])
    know=[(w,str(i+1)) for i,w in enumerate(prior) if len(w)>6]
    return names,phrases,know,bodies
def run(j,f,setup):
    names,phrases,know,bodies=setup
    mem=set();page=[];last=""
    for i,b in enumerate(bodies):
        x=b
        if f[0]:
            for w,a in know:x=re.sub(r"\b"+re.escape(w)+r"\b","^"+a,x)
        for enabled,items,base in [(f[1],names,'A'),(f[3],phrases,'K')]:
            if enabled:
                for k,term in enumerate(items):
                    if term not in x:continue
                    token=chr(ord(base)+k)
                    if term not in mem:
                        a,_,tail=x.partition(term);x=a+term+"="+token+tail.replace(term,token);mem.add(term)
                    else:x=x.replace(term,token)
        if f[2]:
            for term,sign in [(' seconds','s'),(' minutes','min'),(' percent','%'),(' metres','m'),(' hours','h'),(' milliseconds','ms')]:
                x=re.sub(r"(\d)"+term+r"\b",r"\g<1>"+sign,x)
        if f[4] and i:
            a=x.split(" ");p=0
            for l,r in zip(last.split(" "),a):
                if l!=r:break
                p+=1
            if p>=3:x="~"+str(p)+" "+" ".join(a[p:])
        if f[5]:
            x=re.sub(r"\bI(?:’|')ll ","+ ",x)
            x=re.sub(r"\bI(?:’|')ve ","- ",x)
            x=re.sub(r"^Please ","!",x)
        if f[6]:x=re.sub(r"\s*([=:,])\s*",r"\1",x)
        if f[7]:
            x=re.sub(r"\b(the|a|an)\s+","",x,flags=re.I)
        if f[8]:x=x.replace(" and then "," → ").replace(" before "," < ").replace(" after "," > ")
        last=b;page.append((x+' '+literal(j["messages"][i])).rstrip())
    return "\n".join(page)
def search():
    packets0=packets('practice');jobs=[(j,transforms(j)) for j in packets0]
    grid=[];best=None
    for mask in range(512):
        f=[(mask>>i)&1 for i in range(9)]
        row=Counter()
        for j,z in jobs:
            text=run(j,f,z)
            row.update(dict(zip(NAMES,counts(text))))
        costs=[row[k] for k in NAMES]
        grid.append([format(mask,"09b")[::-1],*costs,"tried","open"])
        if best is None or max(costs)<max(best[1:5]):best=grid[-1]
    w=io.StringIO(newline="");writer=csv.writer(w,lineterminator="\n")
    writer.writerow(["switches",*NAMES,"read size","full accuracy"]);writer.writerows(grid)
    save(ROOT/'grid.csv',w.getvalue())
    print(grid[0],best)
    save(ROOT/'GRID.md',f"""# Open text design grid

The [machine grid](grid.csv) contains all 512 subsets of nine switches, ordered left to right as follows.

"""+"\n".join(f"{i}. {s}" for i,s in enumerate(SWITCH,1))+f"""

All cells were tried on the same 96 practice messages as a read-side size screen. The grid explicitly leaves action accuracy open. No reduction here is accepted as a saving. Shared setup is omitted in the screen. A reference to a prior statement still needs the statement on that side. Restoring plain text before delivery would incur the full read cost. An ordinary sender whose existing message was used would also pay the complete write cost. A bare guard cannot be substituted for a protected sentence.

Baseline by counter {grid[0][1:5]}. The smallest worst-counter cell is {best[0]} with {best[1:5]}. This is an exhaustive statement about those switches on this input only. Separate live rounds below use original free protocols grown through blind pairs. No statistical or impossibility judgment is inferred from a length screen.""")
if __name__=="__main__":search()
