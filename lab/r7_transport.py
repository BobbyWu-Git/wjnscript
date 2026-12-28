"""Deterministic transport comparison on project facts. No model accuracy claims."""
from r7_run import *

def events(j):
    # Ordered (source, saved value, expected value, green check, routine).
    if j["kind"]=="lead":
        return [(region,str(v),str(f),True,False) for region,v,f in zip(("east","west"),j["counts"],j["expect"])]
    if j["kind"]=="chain":
        return [("step"+str(n+1),name,f,True,False) for n,(name,f) in enumerate(zip(j["route"][1:],j["expect"]))]
    if j["kind"]=="review":
        return [("draft","limit="+str(j["capacity"]-j["reserve"]),None,True,False),
                ("review",f"Subtract {j['change']}." if j["change"] else "No change.",None,not j["change"],not j["change"])]
    return []
MODES=("direct","board","quiet","predict","check","batch")
def transport(j,mode,count):
    # Test isolated switches against direct delivery. Batch green checks
    # only for independent siblings, never across a dependency.
    rows=events(j)
    writes=[];reads=[];setup=[];lookups=0;received=[]
    pending=[]
    for tag,value,expected,ok,routine in rows:
        if mode=="predict" and expected is not None:
            setup.append(f"{tag} expected {expected}.")
            if value==expected:
                received.append(expected)
                continue
        if mode=="quiet" and routine:
            received.append("No change.")
            continue
        if mode=="check" and tag=="review":
            setup.append("If extra reserve is zero the base draft passes.")
            if ok:
                received.append("No change.")
                continue
        if mode=="board":
            # The work product itself has to be stored and opened.
            writes.append(value)
            reads.append(tag+" = "+value)
            lookups+=1
            pending.append(tag+" ready")
        else:pending.append(tag+" = "+value)
        received.append(value)
    if mode=="batch" and j["kind"]=="lead":pending=["\n".join(pending)]
    writes.extend(pending)
    reads.extend(pending)
    assert received==[row[1] for row in rows]
    return dict(messages=len(pending),words=sum(len(s.split()) for s in pending),opens=lookups,
                tokens=sum(count(s) for s in writes+reads+setup))
def build(stage):
    from counters import counter
    from collections import Counter
    count=counter("o200k_base")
    jobs=[get(case_file(stage,k)) for k in range(get(ROOT/stage/"seed.json")["count"])]
    jobs=[j for j in jobs if events(j)]
    table={}
    for mode in MODES:
        rows=[transport(j,mode,count) for j in jobs]
        table[mode]=dict(sum((Counter(r) for r in rows),Counter()))
    result=dict(jobs=len(jobs),rows=table)
    put(ROOT/stage/"transport.json",encode(result))
    print(result)
if __name__=="__main__":
    import sys
    build(sys.argv[1])
