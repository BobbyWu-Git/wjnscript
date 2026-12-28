"""Independent offline checks of the finite frontier, action files and logs."""
from r8_run import *
from r8_report import verify_local
from replay_round8 import build
from wjnprint import sentences
from r8_variants import verify
import itertools
from fractions import Fraction

def frontier():
    # Choose an empty-word default, then enumerate all subsets sent distinctly.
    # Substituting one symbol for a longer nonempty word cannot cost more.
    best=[100]*8
    for guess in range(8):
        for mask in range(256):
            emitted=[str(x) if (mask>>x)&1 else "" for x in range(8)]
            errors=sum((int(word) if word else guess)!=x for x,word in enumerate(emitted))
            for limit in range(errors,8):
                best[limit]=min(best[limit],sum(map(len,emitted)))
    saved=get(D/"finite.json")
    assert [str(Fraction(x,8)) for x in best]==[d["free_per_cut"] for d in saved["error_frontier"]]
    print("framed total tokens at 0..7 errors over eight cases",best)

def examine(stage):
    r=get(D/stage/"result.json")
    assert build(stage,r)==r
    verify(stage)
    z=verify_local(stage)
    missing=[]
    for i,row in enumerate(r["jobs"],1):
        job=job_at(stage,i)
        for arm in (*ARMS,"local"):
            if arm in ("relay","local"):
                out=sentences(get(file(stage,i,arm)/"log.json"))
                for phase in job["phases"]:
                    if notices(phase["notices"]) not in out:
                        missing.append((i,arm))
                        assert row[arm]["scores"]["failure"] and not row[arm]["scores"]["done"]
            if arm=="local":continue
            sc=row[arm]["scores"]
            if not sc["failure"]:
                for p,msg in zip(job["phases"],sc["deliveries"]):
                    assert msg.startswith(notices(p["notices"]))
    # Do not mask the known service-journal omission in the frozen arm.
    assert missing==([(17,"relay")] if stage=="new" else []),missing
    print("Frozen log omissions",missing)
    print(stage,len(r["jobs"]),"checked jobs")
if __name__=="__main__":
    frontier()
    for stage in sys.argv[1:]:examine(stage)
