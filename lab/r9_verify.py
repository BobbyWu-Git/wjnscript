"""An independent state-counting program. Python 3.10+, standard library only."""
from collections import defaultdict,Counter
from pathlib import Path
from functools import lru_cache
import csv,sys,json
ROOT=Path("round9/finite")

@lru_cache(None)
def compositions(n,cap):
    if not n:return 1
    return sum(compositions(n-i,cap) for i in range(1,min(n,cap)+1))

def plan_counts(n,d,cap):
    # Buckets contain counts by release time, oldest first.
    # At step h accept 0, 1, or 2. Choose how much to leave until later.
    # Leaving sheets behind is legal only on a quiet tick and before expiry.
    ways={():1}
    for _ in range(n):
        nxt=Counter()
        for state,number in ways.items():
            for new in range(3):
                arrivals=state+(new,)
                size=sum(arrivals)
                # Two event choices allow a complete flush, including an empty one.
                nxt[()]+=number*2*compositions(size,cap)
                for left in range(1,size+1):
                    remain=left;back=[]
                    for k in reversed(arrivals):
                        back.append(min(remain,k))
                        remain-=back[-1]
                        if remain==0:break
                    if len(back)<=d:
                        nxt[tuple(reversed(back))]+=number*compositions(size-left,cap)
        yield nxt[()]
        ways=nxt

def add(state,cap,arrive,notice,d):
    # Append consecutive sheets as long as a common delivery instant exists.
    # Count a group when it OPENS, rather than on send.
    fill,age=state
    cost=0
    for _ in range(arrive):
        if not fill:cost+=1
        fill+=1
        if fill==cap:fill=age=0
    if notice or age==d or not fill:return (0,0),cost
    return (fill,age+1),cost

def grouping(n,d):
    # Accumulate every pair of counts, independently of Java's minimization.
    states={((0,0),(0,0),0,0):1}
    for _ in range(n):
        nxt=Counter()
        for (x,y,left,right),mult in states.items():
            for a in range(3):
                for w in (0,1):
                    b,p=add(x,2,a,w,d)
                    c,q=add(y,7,a,w,d)
                    nxt[b,c,left+p,right+q]+=mult
        overlap=Counter()
        for (_,__,l,r),m in nxt.items():overlap[l,r]+=m
        assert all(l>=r for l,r in overlap)
        yield overlap
        states=nxt

def verify(path,n):
    raw=[tuple(map(int,r)) for r in csv.reader(Path(path).read_text().splitlines())]
    assert len(raw)==6*n
    lookup={(h,d):r for h,d,*r in raw}
    assert len(lookup)==len(raw)
    agg=Counter();records=[]
    for d in range(6):
        for h,(plans,hist) in enumerate(zip(plan_counts(n,d,7),grouping(n,d)),1):
            worlds,expected,alerts,old,gaps,fresh,best,maxdelta,example=lookup[h,d]
            assert worlds==6**h==sum(hist.values()) and alerts==h*worlds//2
            assert plans==expected,(h,d,plans,expected)
            assert max(l-r for l,r in hist)==maxdelta
            assert old==sum(l*m for (l,r),m in hist.items())
            assert fresh==best==sum(r*m for (l,r),m in hist.items())
            assert gaps==sum(m for (l,r),m in hist.items() if l>r)
            # Known record toggle on each tick doubles states without changing the schedule.
            mul=2**h
            tally=dict(cases=worlds*mul,plans=plans*mul,alerts=alerts*mul,two=old*mul,
                       worse=gaps*mul,equal=(worlds-gaps)*mul,seven=fresh*mul,minimum=best*mul,
                       improved_gap=(fresh-best)*mul)
            records.append(dict(horizon=h,delay=d,max_gap=maxdelta,example=example,**tally))
            agg.update(tally)
    result=dict(rows=records,totals=dict(agg))
    print(n,dict(agg))
    return result
if __name__=='__main__':
    n=int(sys.argv[2]) if len(sys.argv)>2 else 14
    r=verify(sys.argv[1] if len(sys.argv)>1 else ROOT/'search.csv',n)
    if len(sys.argv)==1:
        (ROOT/'verification.json').write_text(json.dumps(r,indent=1)+'\n',encoding='ascii',newline='\n')
