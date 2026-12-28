from r7_tables import *

def main():
    d=get(ROOT/"trim/result.json")
    b=get(ROOT/"trim_read/result.json")
    w=b["totals"]
    assert len(b["jobs"])==20
    parent=get(ROOT/"fresh/result.json")
    labels=parent["totals"]
    x=labels["normal"]; v=d["totals"]; u=labels["ultra"]
    for key in ("cli","total","strict","raw","direct","nonempty","words","asks","extra_turns","right","credits"):
        print(key,v[key])
    assert len(d["jobs"])==20
    print(sum(y<=.1 for y in d["per_team"]),max(d["per_team"]))
    for scope,key in [("exchange","total"),("client","cli")]:
        suite="R7-diagnostic-"+scope
        row=dict(who="Bobby Wu",suite=suite,program="TALK one deletion",version=suite,model="Sol",date="2026-12-28",
                counter="CLI" if scope=="client" else "o200k_base",scope=scope,grading="artifact checks and blind human-reply judge",
                questions=20,tokens=dict(full=x[key],short=v[key]),right=dict(full=x["right"],short=v["right"]),
                cost=dict(unit="credits",full=round(x["credits"],3),short=round(v["credits"],3)),replies="round7/trim/fresh/runs")
        save(Path("results")/f"r7-diagnostic-{scope}-talk-sol.json",json.dumps(row,indent=2))
        row.update(program="TALK + READ one deletion",replies="round7/trim_read/fresh/runs")
        row["tokens"]["short"]=w[key]
        row["cost"]["short"]=round(w["credits"],3)
        row["right"]["short"]=w["right"]
        save(Path("results")/f"r7-diagnostic-{scope}-both-sol.json",json.dumps(row,indent=2))
    s=["# What happens if the agent stops asking about format?","",
        "The [frozen instruction](../TALK.txt) said “Ask for the reply format.” On routing job 01 the agents started asking each other how to respond. A downstream agent returned an example template in place of the destination. The job failed even after a clarification.",
        "","After seeing the failure we removed just that sentence. The [revised text](TALK.txt) was tested on the **same twenty projects** with fresh contexts. We reused the control receipts and collected a separate blind review for the four human answers. Both TALK alone and TALK + READ were rerun with this same deletion. A change in results can also reflect sampling and cache variation. This is a diagnostic, not another independent confirmation.","",
        "| Version | Correct | CLI tokens | Visible exchange | Credits | Coordination | Share of ultra | Without setup | Questions | Extra turns |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for name,r in [("Normal",x),("Be brief",labels["brief"]),("Ultra",u),("Frozen TALK",labels["talk"]),("One deletion",v),("Frozen TALK + READ",labels["both"]),("One deletion + READ",w)]:
        s.append(f'| {name} | {r["right"]}/20 | {r["cli"]:,} | {r["total"]:,} | {r["credits"]:.3f} | {r["strict"]:,} | {pct(r["strict"],u["strict"])} | {r["raw"]:,} | {r["asks"]} | {r["extra_turns"]} |')
    s+=["",f'The amended instruction met the tenth threshold on {sum(y<=.1 for y in d["per_team"])} of 12 team jobs. Excluding both style texts leaves {pct(v["raw"],u["raw"])} of ultra’s coordination tokens. The program wrote {v["direct"]} peer tokens against {u["direct"]} for ultra. Question counts include any emitted reply containing a question mark or starting with Clarify. Only an explicit clarification triggered an extra turn.',
        "",f'With READ, the amended instruction met the tenth threshold on {sum(y<=.1 for y in b["per_team"])} of 12 jobs. Its coordination count without setup was {pct(w["raw"],u["raw"])} of ultra, and its direct replies used {w["direct"]} tokens.',
        "","The revised TALK run failed the poster review. The reviewer supplied both the new limit of 50 and the reduction of 7 from 57. The builder subtracted 7 again, producing 43. This is a reason to specify the final value directly when it is sufficient.",
        "","[TALK + READ receipts](../trim_read/fresh/runs) · [TALK + READ counts](../trim_read/result.json) · [TALK receipts](fresh/runs) · [Per-job counts](result.json) · [Original study](../fresh/RESULTS.md). Use @@python -B -S r7_trim.py@@ and @@python -B -S r7_trim_read.py@@ as separate processes to verify the diagnostics offline."]
    save(ROOT/"trim/RESULTS.md","\n".join(s).replace("@@",chr(96)))
if __name__=="__main__":main()
