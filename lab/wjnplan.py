"""FIFO planners for independent sheets of two binary findings.
All times are public. No learned decisions or time signals are used here."""
SYMBOLS=55622
SENDER=23231
CLERK=23177
OPERATOR=22868
def width(n,v=SYMBOLS):
    if type(n)!=int or n<1 or type(v)!=int or v<2:raise ValueError("positive block length and alphabet required")
    target=4**n
    lo=0;hi=2*n
    while hi-lo>1:
        m=(hi+lo)//2
        if v**m>=target:hi=m
        else:lo=m
    return hi

def check(events,delay):
    if type(delay)!=int or delay<0:raise ValueError("bad delay")
    for x in events:
        if not isinstance(x,(list,tuple)) or len(x)!=3:raise ValueError("use [sheets, warning, known]")
        a,w,f=x
        if not (type(a)==int and a>=0 and type(w)==bool and type(f)==bool):
            raise ValueError("invalid event")
        yield a,w,f

def schedule_stream(events,delay=5,capacity=7):
    """Events supplied at consecutive ticks. Input ending is a public flush signal."""
    if type(capacity)!=int or not 1<=capacity<=7:raise ValueError("capacity exceeds one symbol")
    wait=[]
    for t,(n,w,f) in enumerate(check(events,delay)):
        if w:yield t,'hold',0
        if f:yield t,'register',0
        wait.extend([t]*n)
        while wait and (w or len(wait)>=capacity or t>=wait[0]+delay):
            yield t,'review',min(capacity,len(wait))
            del wait[:capacity]
    if wait:yield t,'review',len(wait)

def plan(events,delay=5):
    """Exact cost if a request can carry more than one separately framed symbol.
    Needs the complete public time trace, including warnings. Returns appointment sizes."""
    slots=list(check(events,delay))
    born=[];price=[0];prev=[None];start=0;actions=[]
    for t,(n,w,f) in enumerate(slots):
        if w:actions.append((t,'hold',0))
        if f:actions.append((t,'register',0))
        for _ in range(n):
            born.append(t);end=len(born)
            while born[start]+delay<t:start+=1
            val,i=min((price[q]+SENDER+CLERK+2*width(end-q),q) for q in range(start,end))
            price.append(val);prev.append(i)
        if w:start=len(born)
    j=len(born)
    while j:
        k=prev[j];actions.append((born[j-1],'review',j-k));j=k
    return sorted(actions),price[-1]+OPERATOR*sum(w for n,w,f in slots)

def verify_literal_calendar(events,actions,delay):
    slots=list(check(events,delay))
    wanted=[];groups=[]
    for t,(n,w,f) in enumerate(slots):
        if w:wanted.append((t,"hold",0))
        if f:wanted.append((t,"register",0))
    if [x for x in actions if x[1]!="review"]!=wanted:raise ValueError("wrong alert or fact")
    items=[]
    for tick,(n,w,f) in enumerate(slots):
        for _ in range(n):
            items.append((tick,min([tick+delay,len(slots)-1]+[u for u in range(tick,len(slots)) if slots[u][1]])))
    ends=[]
    for t,k,m in actions:
        if k=="review":
            if type(m)!=int or m<1:raise ValueError("invalid batch")
            ends.extend([t]*m)
    if len(ends)!=len(items) or ends!=sorted(ends) or any(not a<=c<=b for (a,b),c in zip(items,ends)):
        raise ValueError("missing or mistimed sheet")
    return True

def cli(argv):
    import json,argparse
    from wjnrelay import parse
    from pathlib import Path
    p=argparse.ArgumentParser(prog='wjnscript plan')
    p.add_argument('events',type=Path)
    p.add_argument('--delay',type=int,default=5)
    p.add_argument('--multiple',action='store_true')
    o=p.parse_args(argv)
    try:
        events=parse(o.events.read_text(encoding='utf8'))
        if type(events)!=list or not events:raise ValueError("supply a public event array")
        if o.multiple:actions,bill=plan(events,o.delay)
        else:
            actions=list(schedule_stream(events,o.delay))
            bill=sum((SENDER+CLERK+2 if k=='review' else OPERATOR if k=='hold' else 0) for t,k,m in actions)
        verify_literal_calendar(events,actions,o.delay)
        for t,k,n in actions:
            line={"hold":"Wake the operator immediately and keep the work on hold.",
                  "review":f"Review and file the next {n} sheet(s) together.",
                  "register":"Record the known fact locally."}[k]
            print(f"At tick {t}  {line}")
        print(f"The fixed-price model charges {bill} tokens.")
        return 0
    except (ValueError,OSError) as exc:
        print("Refused. Hold the work.",exc)
        return 1
