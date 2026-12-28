"""Post-confirmation diagnostic. Only the pasted instruction changes.
All old jobs and scores stay in their original directories.
"""
import r7_run as base
import r7_human as blind
import replay_round7 as replay
from r7_run import get,put,encode,sha,Path,ARMS
import sys
arm=sys.argv[1]
assert arm in ("talk","both")
ROOT=Path("round7/value_read" if arm=="both" else "round7/value")
source=Path("round7/fresh")
def setup():
    assert (ROOT/"TALK.txt").read_bytes()==Path("round7/value/TALK.txt").read_bytes()
    for i in range(4,20,5):put(ROOT/"fresh"/f"{i:02}.json",(source/f"{i:02}.json").read_text())
    put(ROOT/"fresh/seed.json",(source/"seed.json").read_text())
    files=get(Path("round7/freeze.json"))
    for name in (str(ROOT.as_posix())+"/TALK.txt","r7_value.py"):
        files[name]=sha(Path(name).read_bytes())
    put(ROOT/"freeze.json",encode(files))
def redirect():
    base.ROOT=ROOT
    base.case_file=lambda stage,k:source/f"{k:02}.json"
    base.freeze_check()
    blind.ROOT=ROOT
    def route(stage,k,which):
        if which==arm:return base.play(stage,k,which)
        return {"result":get(source/"runs"/f"{k:02}-{which}"/"00.json")["answer"].strip()}
    blind.play=route
def collect(guard=None):
    redirect()
    verdict=blind.grade("fresh",guard)
    p=ROOT/"result.json"
    stored=get(p) if p.exists() else None
    entries=[replay.entry("fresh",k,arm,verdict,stored["jobs"][k] if stored else None) for k in range(20)]
    orig=get(source/"result.json")
    counts=replay.roll(entries)
    rel=[e["counts"]["strict"]/old["ultra"]["counts"]["strict"] for e,old in zip(entries,orig["jobs"]) if e["kind"] in base.KINDS[:3]]
    data=dict(jobs=entries,totals=counts,per_team=rel,by_kind={k:replay.roll([e for e in entries if e["kind"]==k]) for k in base.KINDS})
    if stored:assert stored==data
    else:put(p,encode(data))
    print(counts,"teams meeting target",sum(x<=.10 for x in rel),len(rel))
if __name__=="__main__":collect()
