"""Cost-grid experiments. No hidden key, person, context or handover is sent in a grid."""
import itertools,json,sys,math,re,random
from line_search import price
from render import *
RULES=["max4","sum","maxRelative","pareto","o200k","cl100k","Qwen","DeepSeek"]
def shorten(row,n):
    if n==0:return row
    pred=[
        (r"(?<=\d) (?=(?:kg|cm|mm|km|ms|m²|min|px|Wh|NTU|L)\b)",""),
        (r", +",","),
        (r"; +",";"),
        (r": +",":"),
        (r"\s+([/+&=<>])\s+",r"\1"),
        (r"(?<=\w) and (?=\w)"," & "),
        (r"(?<=\d) (?:minutes|minute)\b","min"),
        (r"(?<=\d) (?:seconds|second)\b","s"),
    ]
    if n==9:use=range(8)
    elif n==10:use=(2,3,4,6,7)
    elif n==11:use=(0,1,2,3)
    else:use=[n-1]
    x=row
    for j in use:
        y=re.sub(*pred[j],x)
        if max(price(y))<max(price(x)):x=y
    return x
def generate(r):
    start=allrows("ultra") if r==3 else allrows("front") if r==4 else allrows(f"wave{r-1}a")
    if r==3:opts=list(zip(start,*(allrows("cut"+str(i)) for i in range(8))))
    elif r==4:opts=[[shorten(s,i) for i in range(12)] for s in start]
    else:
        # Search local compatible spellings as sets, not a one-way cascade.
        opts=[]
        safe=[(" at least "," >="),(" at most "," <="),(" more than "," >"),(" otherwise ",", else "),(" minutes"," min"),(" seconds"," s"),(" photographs"," photos"),(" approximately "," ~"),(" versus "," vs "),(" and "," & "),(" immediately "," now "),(" identical "," same ")]
        for s in start:
            choices=[(a,b) for a,b in safe if a in s][:7]
            variants=[s]
            for a,b in choices:variants+= [x.replace(a,b) for x in variants]
            opts.append([s]+[x for x in variants[1:] if max(price(x))<max(price(s))])
    return [list(dict.fromkeys(v)) for v in opts]
def key(x,i,base):
    if i==0:return (max(x),sum(x))
    if i==1:return (sum(x),max(x))
    if i==2:return (max(a/b for a,b in zip(x,base)),sum(x))
    if i==3:return (int(any(a>b for a,b in zip(x,base))),max(x),sum(x))
    return x[i-4],max(x),sum(x)
def prepare(r):
    opts=generate(r)
    ranks=[[[*price(s)] for s in v] for v in opts]
    (B/f"grid{r}.json").write_text(json.dumps(ranks)+"\n")
    print("grid",r,"distinct line candidates",sum(map(len,opts)))
    for i,rule in enumerate(RULES):
        indices=[min(range(len(v)),key=lambda j:key(v[j],i,v[0])) for v in ranks]
        rows=[v[a] for v,a in zip(opts,indices)]
        m=f"wave{r}"+chr(97+i)
        write(m,rows)
        print(m,rule,summary(m),counts("\n".join(rows[:20])))
if __name__=="__main__":prepare(int(sys.argv[1]))
