"""Minimum failed merges among factorized signs. Exact enumeration, no private text."""
from r20_select import *
import math
import string,itertools,statistics
V24=root('r24')
def rectangles():
    common=vocab()
    abc=string.ascii_lowercase
    misses={x:sum(1<<i for i,y in enumerate(abc) if x+y not in common) for x in abc}
    best=999;cnt=0;arg=None;size=0;bal=0;windows=Counter()
    # Enumerate the 20 selected columns. For a fixed set, rows have independent costs.
    for drop in itertools.combinations(range(26),6):
        mask=((1<<26)-1)^sum(1<<n for n in drop)
        found=sorted(((v&mask).bit_count(),key) for key,v in misses.items())
        val=sum(x[0] for x in found[:20]);windows[val]+=1
        if val<best:
            arg=(''.join(x[1] for x in found[:20]),''.join(y for i,y in enumerate(abc) if mask>>i&1))
            best=val;cnt=0
        if val==best:cnt+=1
        size+=1
        bal=max(bal,sum(x[0]==0 for x in found))
    assert size==math.comb(26,6)
    x,y=arg
    invalid=[i+j for i in x for j in y if i+j not in common]
    assert len(invalid)==best
    free=sorted({i+j for i in abc for j in abc if i+j in common and (i not in x or j not in y)})
    print("optimum",size,best,cnt,bal,x,y,invalid)
    return dict(rows=x,columns=y,minimum=best,ways=cnt,maxrows=bal,subsets=size,prices=windows,repair=dict(zip(invalid,free)))
def check(v):
    # 400 distinguishable spellings. Replacing a hole by a spare sign keeps two-character framing.
    xs,ys=v["rows"],v["columns"]
    matrix=[v["repair"].get(a+b,a+b) for a in xs for b in ys]
    assert len(set(matrix))==400
    assert all(ct(s)==(1,1,1,1) for s in matrix)
    return matrix
def grid(v):
    data=dataset();j,d,ms,topics=data
    rows=[]
    for order in itertools.permutations('STFA'):
        shape=''.join(order[:2])+'N'+''.join(order[2:])
        keys={x:(v['rows'] if i%2==0 else v['columns'])[:len(d[x])] for i,x in enumerate(order)}
        eval0=evaluate(data,keys,shape)
        codes=[signal(t,shape,keys,body(m)) for t,m in zip(topics,ms)]
        eval0['exceptions']=[i for i,(s,t) in enumerate(zip(codes,topics),1) if t and (s[:2] in v["repair"] or s[-2:] in v["repair"])]
        rows.append(eval0)
    return sorted(rows,key=lambda x:(max(x["total"]),len(x["exceptions"]),sum(x["total"]),max(x["book"])))
def check_numbers(matrix):
    # At most 400 × 1,000 × two orientations. Every digit run splits off.
    # Verify the actual token counts for both orientations. Avoid an unbounded cache of these strings.
    from counters import counter
    from guard11 import wait_room
    counters=[counter(n) for n in NAMES];n=0
    sizes=Counter()
    for i in range(1000):
        if i%50==0:wait_room()
        q=str(i);expected=(2,2,len(q)+1,2)
        for m in matrix:
            for s in (q+m,m+q):
                val=tuple(c(s) for c in counters)
                assert val==expected,(s,val,expected)
                n+=1;sizes[str(val)]+=1
    return dict(total=n,counts=sizes)
def run(full=False):
    v=rectangles();write(V24/"rect.json",v)
    matrix=check(v)
    a=grid(v);write(V24/'grid.json',a)
    print(a[0])
    if full:
        x=check_numbers(matrix);print(x);write(V24/'boundaries.json',x)
if __name__=="__main__":run("full" in sys.argv)
