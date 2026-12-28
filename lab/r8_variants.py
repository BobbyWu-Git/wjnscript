"""Exhaustive verification for the additional access setting, with private choices varied."""
from r8_local import *
import itertools
def case(doc,n,v):
    p=doc["phases"][n]; pairs=p["pairs"]
    payload=request(doc,n)
    payload["signed"]="\n".join(
        f"{i+1}. {field}. First {names[0]}, second {names[1]}. The signed review supersedes {names[1-x]} and selects {names[x]}."
        for i,(field,names,x) in enumerate(zip(p["fields"],pairs,bits(v))))
    answer=resolve(payload)
    assert answer["artifact"]==target(p,v)
    assert answer["notice"]==notices(p["notices"])
    return answer["artifact"]
def verify(stage):
    size=get(D/stage/"seed.json")["count"]
    for i in range(1,size+1):
        doc=job_at(stage,i)
        assert len({(case(doc,0,a),case(doc,1,b)) for a,b in itertools.product("01234567",repeat=2)})==64
    print(stage,"local combinations",size*64)
if __name__=="__main__":verify(sys.argv[1])
