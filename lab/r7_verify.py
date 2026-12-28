"""Inspect the recorded turns and split the coordination and runtime costs."""
from replay_round7 import *
def check(stage):
    result=get(ROOT/stage/"result.json")
    assert build(stage,result)==result
    for a in ARMS:
        d=result["totals"][a]
        assert d["cached"]+d["fresh"]+d["generated"]==d["cli"]
        assert d["read"]+d["start"]+d["generated"]==d["cli"]
        assert d["total"]==d["written"]+d["read"]
        assert d["nonempty"]+d["quiet"]>=sum(row[a]["kind"]=="lead" for row in result["jobs"])*2
        assert d["extra_turns"]==d["calls"]-sum(dict(lead=3,chain=5,review=3,solo=2,human=1)[row[a]["kind"]] for row in result["jobs"])
    print(stage,"verified",len(result["jobs"]),"jobs",sum(v["calls"] for v in result["totals"].values()),"calls")
if __name__=="__main__":
    for stage in sys.argv[1:]:check(stage)
