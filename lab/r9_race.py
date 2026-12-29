"""Practice-only structural search. Every branch encodes the same correct register and filing work.
These are oracle action counts and boundary tokens, not model receipts."""
from r9_run import *
from counters import counts
from collections import Counter
from functools import lru_cache
size=lru_cache(None)(counts)
# Each row is executable. A mechanical report can go between peers, to verification, or be consumed locally.
# The message unit is a field, sheet, or maximal group. A relay may translate the sender's content.
CONFIG=[
("Copy source prose","prose","names","sheet","split"),
("Reconstruct from diff","diff","names","sheet","split"),
("Transmit keyed object","json","names","sheet","split"),
("Transmit positional register","row","names","sheet","split"),
("React only to failed test","failed","names","sheet","split"),
("Machine writes, human verifies","verify","names","sheet","split"),
("Bundle register verification","group","names","batch","split"),
("Consume register locally","local","names","sheet","split"),
("One message per field","local","digit","field","split"),
("Shared alternatives, transmit positions","local","positions","sheet","split"),
("Receiver expands a letter","local","expand","sheet","split"),
("Sender uses names, relay packs","local","reduce","sheet","split"),
("One letter per sheet","local","pack","sheet","split"),
("Batch names","local","names","batch","split"),
("Batch positional text","local","positions","batch","split"),
("Concatenate sheet codes","local","concat","batch","split"),
("Two-sided joint coding","local","pack","batch","split"),
("Urgent desk, eager filing","local","pack","sheet","merge"),
("Warning with full names","local","names","batch","merge"),
("Warning with receiver expansion","local","expand","batch","merge"),
("Warning with sender reduction","local","reduce","batch","merge"),
("One code at deadline","local","pack","batch","merge"),
("Flush full queue immediately","local","pack","ready","merge"),
("Offline interval packing","local","pack","offline","merge")]
def oracle(j,spec):
    name,reg,codec,unit,op=spec
    ev=j["events"];rows=j["records"]
    schedule0=list(schedule(ev,separate=unit in ["sheet","field"],closed=False))
    seen=Counter();wakes=wait=0;wire=[]
    private=[];filed=[]
    def send(a,b):
        wire.append((a,b))
    for kind,t,ids,literal in schedule0:
        if kind=="hold":
            send("",literal)
            wakes+=op=="split"
            continue
        if unit=="offline":
            # Lookahead only for the tie breaker. Never use a later arrival before its time.
            t=max(ev[i]["at"] for i in ids)
        elif unit=="ready" and (len(ids)==2 or ids[-1]==len(ev)-1):
            t=max(ev[i]["at"] for i in ids)
        for i in ids:
            assert ev[i]["at"]<=t<=ev[i]["at"]+5
            wait+=t-ev[i]["at"]
            e=ev[i]
            if reg=="local" or reg=="group" or (reg=="failed" and not e["stats"]["exit"]):continue
            s={"prose":rows[i]["report"],"diff":report(e["stats"]),"json":json.dumps(e["stats"]),
                "row":localcheck(e),"failed":report(e["stats"]),"verify":report(e["stats"])}[reg]
            wakes+=1
            send("" if reg=="verify" else s,s)
        if reg=="group":
            wakes+=1
            send("","\n".join(report(ev[i]["stats"]) for i in ids))
        # Build all codewords from decisions. The correct answers are an oracle for this search only.
        pairs=[ev[i]["pairs"] for i in ids]
        desired=[x for i in ids for x in rows[i]["key"]]
        opts=[p for sheet in pairs for p in sheet]
        positions=[str(p.index(x)+1) for p,x in zip(opts,desired)]
        letter=next(c for c,v in book(len(ids)).items() if list(v)==positions)
        assert decode(pairs,letter)[0]==desired
        names=", ".join(desired)
        if unit=="field":
            for x in positions:send(x,x)
            wakes+=2*len(positions)
        else:
            wakes+=2
            if codec=="names":send(names,names)
            elif codec=="positions":send(" ".join(positions)," ".join(positions))
            elif codec=="expand":send(letter,names)
            elif codec=="reduce":send(names,letter)
            elif codec=="concat":
                parts=[next(c for c,v in book(1).items() if list(v)==positions[k:k+2]) for k in range(0,len(positions),2)]
                send(" ".join(parts)," ".join(parts))
            else:send(letter,letter)
        for i in ids:seen[i]+=1
    assert seen==Counter({0:1,1:1})
    traffic=[sum(size(x)[k] for ab in wire for x in ab) for k in range(4)]
    return [wakes,*traffic,wait]
def main():
    results=[]
    for config in CONFIG:
        v=list(map(sum,zip(*(oracle(job("dev",i),config) for i in range(1,13)))))
        results.append([v,config])
    results.sort()
    lines=["# Practice search","","These are local, correct-choice simulations over 12 development jobs. Each protects all literal notices. The counts assume exact execution, omit setup and use new message content. They are not measured client costs. Every row is defined in [the program](../r9_race.py).","","| Strategy | Wakes | o200k | cl100k | Qwen | DeepSeek | Waiting ticks |","|---|---:|---:|---:|---:|---:|---:|"]
    for v,c in results:lines.append("| "+c[0]+" | "+" | ".join(map(str,v))+" |")
    lines+=["","The order is lexicographic by wakes, token counts and delay. The first four inform the combined approach. Offline packing sees future arrival times and only supplies a bound on delay. In the two-sheet workflow the second sheet is known to be the last. A live service can flush immediately on that fact. The deadline variant instead waits on a final singleton. An early warning always flushes. The measurements of model performance are separate.","","[Measured race](dev/RESULTS.md) · [Frozen jobs](new/RESULTS.md)"]
    (D/"SEARCH.md").write_text("\n".join(lines)+"\n",encoding="utf8",newline="\n")
    print(results[:4])
if __name__=="__main__":main()
