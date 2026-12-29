"""Render the locked comparisons. Run after r10_score.py score and r10_review.py score."""
from r10_score import *
from r10_review import score_review,C
from pathlib import Path
import csv,io,json,sys,statistics
from r8_report import save
titles={"normal":"Normal","ultra":"Caveman ultra","bundle":"Frozen round 9","wide":"Round 10"}
def arms(stage):
    return ARMS if stage=="new" else ("normal","wide")
def fold(data,k,cond=lambda t:True):
    total=Counter();n=0
    for t in data['jobs']:
        if t['arm']==k and cond(t):
            total.update(t['stats']);n+=1
    return n,total
def card(data,stage,cond=lambda t:True):
    a=arms(stage)
    out=["| Astra low | All tokens/job | Credits/job | Tokens/handover | Requests/job | Correct | Lost facts | Seconds/job |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k in a:
        n,v=fold(data,k,cond);m=2*v["sheets"] if stage=="new" else n
        out.append(f'| {titles[k]} | {v["cli"]/n:,.1f} | {v["credits"]/n:.4f} | {v[NAMES[0]]/m:.3f} | {v["wakes"]/n:.2f} | {v["correct"]}/{n} | {v["lost"]} | {v["seconds"]/n:.1f} |')
    return out
def render(stage):
    root=D/stage
    r=get(root/"counts.json")
    s=r["total"];a=arms(stage)
    b=s["normal"];v=s["wide"]
    n=20 if stage=="new" else 10
    m=2*b["sheets"] if stage=="new" else n
    out=card(r,stage)
    out+=["",f'Round 10 kept **{v["cli"]/b["cli"]:.2%}** of normal client tokens and **{v["credits"]/b["credits"]:.2%}** of estimated credits. Correct jobs were **{v["correct"]} vs {b["correct"]}**.']
    if stage=="new":
        for key in ("bundle","wide"):
            t=s[key];u=s["ultra"]
            misses=[f for f,ok in r["gate"][key].items() if not ok]
            out+=["",f'{titles[key]} used {t["cli"]/b["cli"]:.2%} of normal tokens, {t["credits"]/b["credits"]:.2%} of normal credits and {t[NAMES[0]]/u[NAMES[0]]:.2%} of ultra message traffic. '+('Missed '+', '.join(misses)+'.' if misses else 'Met all four thresholds on these jobs.')]
        out+=["",f'The denominator is {m} original handovers over {b["sheets"]} sheets. Each pass has a machine register handover and a review handover. Every literal operator read is charged. No extra denominator is granted for holds or packet splitting.',
              "","## Where the map was available","","The new service files locally in sixteen jobs. On the other four it uses the frozen private clerk. Map availability is fixed by job before running the comparison. Jobs with more sheets are concentrated in the map-available subset. Compare methods on the same rows.","",
              *card(r,stage,lambda x:x['stats']['map']==1),"","### Private clerk required","",*card(r,stage,lambda x:x['stats']['map']==0),
              "","### Seven-sheet jobs only","",*card(r,stage,lambda x:x['stats']['sheets']==7)]
    else:
        out+=["",f'The ten code reviews have one decision handover per job and one literal operator notice read in both arms. Both arms keep the original hold. The final repairs passed {v["passed"]}/60 behavior checks vs {b["passed"]}/60. The intermediate version changes one function and is expected to retain the second defect.',
              "",'No ultra arm was specified for this workflow. '+("Met both cost conditions." if 2*v['cli']<=b['cli'] and 2*v['credits']<=b['credits'] else "Missed at least one half-bill condition.")+" The brief targets closed choices, with two candidate patches for each of two findings. This does not measure open-ended code generation."]
    out+=["","## Client receipts","","| Arm | All tokens | Input | Cached input | Output | Credits | Requests | Starts | Sum seconds |",
          "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k,t in s.items():
        out.append(f'| {titles[k]} | {t["cli"]:,} | {t["input"]:,} | {t["cached"]:,} | {t["output"]:,} | {t["credits"]:.5f} | {t["wakes"]} | {t["starts"]} | {t["seconds"]:.1f} |')
    out+=["","All client input and output are included. Cached input is a subset of input, reasoning is in output. Subtract the preceding cumulative receipt once per continuation. Approximate credits use 200 per million uncached input, 10 per million cached and 1,000 per million output under the [Astra rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business). Time sums per-call elapsed seconds and includes service waits. Jobs overlapped. Admission waits and offline script execution are outside the timer.",
          "","## New message content","","| Arm | Written | Read | Style or book | Visible exchange | o200k | cl100k | Qwen | DeepSeek |","|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k,t in s.items():
        out.append(f'| {titles[k]} | {t["written"]} | {t["read"]} | {t["style"]:,} | {t["exchange"]:,} | '+" | ".join(str(t[x]) for x in NAMES)+' |')
    out+=["","The written column includes any refused attempts. Each receiver input counts once when first supplied. The visible exchange also includes role prompts, style, evidence, local output and generated text. Repeated context and system setup are charged to the client bill. Lost facts count wrong choices"+(" and missing or wrong register fields" if stage=="new" else "")+". A wrong action or missing hold separately fails the job.",
       "","## Errors by job","","| Job | Arm | Missing or wrong facts | Action errors | Missed holds |","|---|---|---:|---:|---:|"]
    count=0
    for j in r["jobs"]:
        t=j["stats"]
        if t["correct"]:continue
        count+=1
        path=f'runs/{j["i"]:02}-{j["arm"]}/record.json'
        out.append(f'| [{j["i"]}]({path}) | {titles[j["arm"]]} | {t["lost"]} | '+(str(t["misfiled"]) if stage=="new" else str(6-t["passed"])+" failed checks")+f' | {t["holds"]} |')
    if not count:out.append('| None | | | | |')
    out+=["","[Cases](cases) · [Replies](runs) · [All measurements](counts.json) · [Per-job CSV](jobs.csv) · [Limits](../PLAIN.md)"]
    save(root/"RESULTS.md","\n".join(out))
    print("\n".join(out[:9]))
    buf=io.StringIO(newline="")
    w=csv.writer(buf,lineterminator="\n")
    keys=list(r["jobs"][0]["stats"])
    w.writerow(["job","arm",*keys])
    for j in r["jobs"]:w.writerow([j['i'],j['arm'],*(j['stats'][f] for f in keys)])
    save(root/"jobs.csv",buf.getvalue())
    for k,t in s.items():
        for scope in ("client","exchange"):
            metric="cli" if scope=="client" else "exchange"
            suite=f"R10-{stage}-{scope}"
            record=dict(who="Bobby Wu",suite=suite,program=titles[k],version=suite,model="Astra low",date="2026-12-29",
                counter="CLI" if scope=="client" else NAMES[0],scope=scope,grading="register, choices, actions and holds" if stage=="new" else "two patches, six behavior checks and hold",
                questions=n,tokens=dict(full=b[metric],short=t[metric]),right=dict(full=b["correct"],short=t["correct"]),
                cost=dict(unit="credits",full=round(b["credits"],5),short=round(t["credits"],5)),replies=f"round10/{stage}/runs")
            save(Path("results")/f"{suite.lower()}-{k}-astra.json",json.dumps(record,indent=2))
def practice_report():
    sel=choose()
    assert sel==get(D/"selection.json")
    out=["# Practice widths","","| Sheets | Interface | Jobs right | All tokens/job | Credits/job | Book/job | Written/job | Most on one counter |","|---:|---|---:|---:|---:|---:|---:|---:|"]
    for t in sel["practice"]:
        n=t["total"]
        out.append(f'| {t["n"]} | {t["mode"]} | {t["right"]}/{n} | {t["cli"]/n:,.1f} | {t["credits"]/n:.4f} | {t["style"]/n:,.1f} | {t["written"]/n:.2f} | {max(t["max_tokens"])} |')
    out+=["","The theoretical capacity is seven sheets under a one-slot contract. The largest perfect observed batch was seven in both interfaces. A real Astra low reviewer sent one ordinary token for fourteen binary choices on each of twelve seven-sheet direct trials. A local program with the correct map decoded and filed them. This tests a model writer and a software receiver. It does not show a second model could memorize or read that table.",
          "","The one-token setup used a lexicographic choice grid. Resolve each sheet as one of A through D, locate the row by the first five letters, then choose one of sixteen columns with the last two. The 16,384 possible output words are alphabetic strings in the four-way intersection. Each writer got the table anew. The alternative writes the A–D sequence itself in one response. Its actual tokens count in full.",
          "","The preset tie-break selected the seven-letter sequence because its whole-client cost was lower. Both modes get the same twelve witness sets per width. Perfect on twelve is weak evidence for reliability. With independent trials, zero losses out of twelve still permits a one-sided 95% upper loss rate of 22.1%.",
          "","[Practice agreement](../PRACTICE.md) · [Exact selection](../selection.json) · [Receipts](runs)"]
    save(D/"practice"/"RESULTS.md","\n".join(out))
    print("\n".join(out[:10]))
if __name__=="__main__":
    practice_report()
    for s in sys.argv[1:]:render(s)
