"""Demonstrate the mechanical alphabet. No language model is asked to memorize it."""
from pathlib import Path
from counters import counts
import json,itertools,hashlib
ROOT=Path("round9/finite")
def alphabet():
    data=(ROOT/"alphabet.jsonl").read_bytes()
    assert hashlib.sha256(data).hexdigest()==json.loads((ROOT/"alphabet.json").read_bytes())["sha256"]
    values=[json.loads(s)[0] for s in data.splitlines()]
    assert len(values)==len(set(values))==55622
    return [x for x in values if x.isprintable() and x==x.strip()]
def pack(world,table):
    if len(world) not in range(1,8) or any(type(x)!=int or not 0<=x<4 for x in world):
        raise ValueError("one to seven sheets with ranks zero to three required")
    return table[sum(x*4**k for k,x in enumerate(reversed(world)))]
def unpack(s,n,inverse):
    if type(n)!=int or not 1<=n<=7 or s not in inverse or inverse[s]>=4**n:raise ValueError("unrecognized group")
    return tuple(inverse[s]//4**k%4 for k in reversed(range(n)))
if __name__=="__main__":
    table=alphabet();inverse={s:i for i,s in enumerate(table)}
    cases=0
    for n in range(1,8):
        for w in itertools.product(range(4),repeat=n):
            s=pack(w,table)
            assert counts(s)==(1,1,1,1) and unpack(s,n,inverse)==w
            cases+=1
    print("Printable trimmed",len(table),"exhaustive round trips",cases)
