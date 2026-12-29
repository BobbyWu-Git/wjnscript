"""Fresh invented families reserved for the new reader comparison. No scoring key enters a prompt."""
from r9_run import *
import r9_data as source
ROOT=D/"astra"
FRESH=[
 ("mosaic","mosaic restoration","glass tesserae","edge curvature color finish","The restoration team is comparing a measured drawing with the panel under neutral light. Border pieces are counted separately from the centre. The earlier estimate included loose pieces from the adjacent frame. The team keeps each tray in its original sequence."),
 ("atlas","trail atlas","map squares","scale boundary contour shading","A survey party measured the track from the southern edge of the printed sheet. The earlier edition started at the footbridge. A square on the fold appears on both leaves but belongs to the western one. The editor marked the proposed correction on tracing paper.")]
def generate(seed):
    verify()
    old=source.D;families=source.TYPES
    source.D=ROOT;source.TYPES=FRESH
    try:
        write(ROOT/'fresh'/'seed.json',dict(seed=seed))
        for i in range(1,21):
            doc=source.makecase("fresh",i,seed)
            write(source.base("fresh",i)/"job.json",doc)
    finally:source.D=old;source.TYPES=families
def lock():
    return {f:sha(Path(f).read_bytes()) for f in ["r9_fresh.py","r9_run.py","r9_score.py","round9/freeze.json","round9/astra/PLAN.md"]}
if __name__=="__main__":
    import secrets
    write(ROOT/"freeze.json",lock())
    p=ROOT/"fresh/seed.json"
    generate(get(p)["seed"] if p.exists() else secrets.randbits(61))
    print("fresh",len(list((ROOT/"fresh/cases").glob("*/job.json"))))
