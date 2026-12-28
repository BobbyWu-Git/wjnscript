"""Preserve the WJNscript comparison counts separately."""
from r7_tables import *

def main():
    orig=get(ROOT/"fresh/result.json")
    u=orig["totals"]["ultra"]
    x=orig["totals"]["normal"]
    fields=["name","kind","right"]+KEYS
    lines=["# Sending a replacement once","",
        "During the [first diagnostic](../trim/RESULTS.md), two builders applied an adjustment a second time. On the poster review 57 was supposed to become 50. The reviewer included both 50 and the instruction to subtract seven. The builder returned 43. On the tray review the builder returned 18 instead of 25.",
        "","The [final-value instruction](TALK.txt) explicitly requests a replacement as the final value alone. It also shortens other wording. These are new executions on the same twenty projects with the same comparison receipts. Because the wording was chosen after examining failures, these figures are exploratory and do not replace the [original result](../fresh/RESULTS.md).",
        "","| Approach | Correct | Client | Read | Written | Credits | Coordination | Share of ultra | Without paste | Questions | Additional turns |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    def row(name,r):
        lines.append(f'| {name} | {r["right"]}/20 | {r["cli"]:,} | {r["read"]:,} | {r["written"]:,} | {r["credits"]:.3f} | {r["strict"]:,} | {pct(r["strict"],u["strict"])} | {r["raw"]:,} | {r["asks"]} | {r["extra_turns"]} |')
    for arm in ARMS:row(LABEL[arm],orig["totals"][arm])
    for name,folder in (("One deletion","trim"),("One deletion + READ","trim_read")):
        row(name,get(ROOT/folder/"result.json")["totals"])
    notes=[]
    for arm,name,folder in [("talk","Final value","value"),("both","Final value + READ","value_read")]:
        p=ROOT/folder/"result.json"
        if not p.exists():
            notes.append(name+" stopped for usage. No score.")
            continue
        result=get(p)
        assert len(result["jobs"])==20
        v=result["totals"]
        row(name,v)
        labels=[str(x["k"]).zfill(2) for x in result["jobs"] if not x["done"]]
        missed=", ".join(labels) if labels else "none"
        notes.append(f'{name} met the 10% threshold on {sum(x<=.1 for x in result["per_team"])}/12 team jobs. Without the style instructions the coordination count was {pct(v["raw"],u["raw"])} of ultra. The replies alone took {v["direct"]} tokens against {u["direct"]} for ultra. Human answers passed {result["by_kind"]["human"]["right"]}/4. Failed jobs — {missed}. [Counts](../{folder}/result.json) · [Replies](../{folder}/fresh/runs).')
        for scope,key in [("exchange","total"),("client","cli")]:
            suite="R7-value-"+scope
            rec=dict(who="Bobby Wu",suite=suite,program=name,version=suite,model="Sol",date="2026-12-28",
                    counter="CLI" if scope=="client" else "o200k_base",scope=scope,grading="artifact checks and blind human-reply judge",
                    questions=20,tokens=dict(full=x[key],short=v[key]),right=dict(full=x["right"],short=v["right"]),
                    cost=dict(unit="credits",full=round(x["credits"],3),short=round(v["credits"],3)),replies=f"round7/{folder}/fresh/runs")
            save(Path("results")/f"r7-value-{scope}-{arm}-sol.json",json.dumps(rec,indent=2))
    lines+=[""]+["- "+s for s in notes]+["","Use @@python -B -S r7_value.py talk@@ and @@python -B -S r7_value.py both@@ to verify recorded data in separate processes. See the [counting method](../METHOD.md)."]
    save(ROOT/"value/RESULTS.md","\n".join(lines).replace("@@",chr(96)))
if __name__=="__main__":main()
