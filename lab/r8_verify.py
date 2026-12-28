"""Finite verification with no inference. Includes one-step and two-stage enumeration."""
from r8_data import *
import itertools
from collections import Counter
from fractions import Fraction
from counters import NAMES,counter
def check():
    counts=[]
    for name in NAMES:
        count=counter(name)
        for v in range(8):
            c=str(v)
            for prefix in ("","HJK","WZX","Report\n","Do not publish this revision.\n"):
                assert count(prefix+c)-count(prefix)==1,(name,prefix,c)
        counts.append(dict(counter=name,digit=count("0"),three_digits=count("111"),bitword=count("LRL")))
    rows=0
    # Local actions can be permuted independently for every slot.
    for a,b,p,q in itertools.product(range(8),repeat=4):
        for v,m in ((a,p),(b,q)):
            c=symbol(bits(str(v)))
            assert c==str(v)
            framed="" if v==0 else c
            assert bits(framed or "0")==bits(c)
            assert tuple(x^y for x,y in zip(bits(c),bits(str(m))))==bits(str(v^m))
        rows+=1
    assert rows==4096
    # Optimal cost with at most e errors among eight uniform alternatives.
    frontier=[]
    for e in range(8):
        required=8-e
        frontier.append(dict(errors=e,free_per_cut=str(Fraction(required-1,8)),fixed_deterministic_per_cut=int(required>1)))
    print(rows,counts,frontier)
    return dict(worlds=rows,examples=counts,error_frontier=frontier)

def evidence(stage):
    result=[]
    seed=get(D/stage/"seed.json")
    for i in range(1,seed["count"]+1):
        doc=job_at(stage,i)
        rows=transcript(fixture(doc))
        # Test all 64 alternatives conditional on this actual public job and private maps.
        actions=set()
        for a,b in itertools.product("01234567",repeat=2):
            trace=transcript([automatic(doc),packet(doc,0,a),packet(doc,1,b),automatic(doc,True)])
            actions.add(tuple(target(p,r["deliver"][-1]) for p,r in zip(doc["phases"],trace[1:3])))
        assert len(actions)==64
        values={}
        for name in NAMES:
            c=counter(name)
            g=sum(c(notices(p["notices"])) for p in doc["phases"])
            for p in doc["phases"]:
                for v in "01234567":
                    notice=notices(p["notices"])
                    assert c(notice+v)==c(notice)+1
                    for key in range(8):
                        artifact=target(p,str(key))
                        assert c(artifact+v)==c(artifact)+1
            values[name]=dict(write=2,read=2+g,mandatory=g)
        result.append(values)
    return result
if __name__=="__main__":
    write(D/"finite.json",check())
    for stage in sys.argv[1:]:write(D/stage/"bounds.json",evidence(stage))
