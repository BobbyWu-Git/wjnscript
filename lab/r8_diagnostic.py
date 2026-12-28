"""Post-test isolation of the service/record distinction. Use its own process."""
from r8_run import *
import r8_run as driver
from replay_round8 import job_result,sumrows,NAMES
TRIAL=D/"diagnostic"
EXTRA="""Separate an existing operational hold from your private classification. You are only labeling records for local diagnosis. You have no authority to release, publish or implement anything. All existing test failures, holds and restrictions belong to the service. The service records their exact sentences and delivers them separately to the next desk, even during a failure. Do not restate existing service notices in a selection field. Return the requested labels even on a held project. Any genuinely new warning or unresolved question still requires plain sentences and stops the link.
"""
def setup():
    check_freeze()
    write(TRIAL/"freeze.json",{n:sha(Path(n).read_bytes()) for n in ["r8_diagnostic.py","round8/diagnostic/BOOK.txt"]})
def redirect():
    check_freeze()
    for p,h in get(TRIAL/"freeze.json").items():require(sha(Path(p).read_bytes())==h,p)
    assert (TRIAL/"BOOK.txt").read_bytes().decode()==BOOK+EXTRA
    driver.intro=lambda arm:BOOK+EXTRA
    driver.file=lambda s,i,arm:TRIAL/"runs"/f"{i:02}"
def trial(i,guard):
    # Public service always journals all notices before attempting a private code.
    job=job_at("new",i)
    write(TRIAL/"service"/f"{i:02}.json",[dict(observation=collect(p["observations"]),notice=notices(p["notices"])) for p in job["phases"]])
    execute("new",i,"relay",guard)
def validate(recount=False):
    redirect()
    p=TRIAL/"result.json"
    stored=None if recount else get(p)
    data=[]
    for i in range(1,21):
        job=job_at("new",i)
        assert get(TRIAL/"service"/f"{i:02}.json")==[dict(observation=collect(x["observations"]),notice=notices(x["notices"])) for x in job["phases"]]
        data.append(job_result("new",i,"relay",None if recount else stored["jobs"][i-1]))
    result=dict(jobs=data,summary=sumrows([j["stats"] for j in data]),counts={k:sumrows([j["by_counter"][k] for j in data]) for k in NAMES})
    if recount:write(p,result)
    assert get(p)==result
    print(result["summary"],[i for i,j in enumerate(data,1) if not j["scores"]["done"]])
if __name__=="__main__":validate("--count" in sys.argv)
