"""Build both scorecards from the replay. No inference."""
from r9_score import *
from r8_report import save
import io
TITLE=dict(zip(ARMS,["Normal","Be brief","Caveman ultra","WJNscript 9","Without 1 · wake to verify","Without 2 · separate","Without 3 · manual reports"]))
def summary(stage):
    data=get(D/stage/"counts.json")
    groups=data["total"];components=data["finite"]["total"]
    n=12 if stage=="dev" else 20
    main=groups["bundle"]
    def billed(k):
        runs=[j["stats"] for j in data["jobs"] if j["arm"]==k and not j["stats"].get("missing_usage")]
        return (sum(s["cli"] for s in runs)/len(runs),sum(s["credits"] for s in runs)/len(runs))
    normal=groups["normal"]
    ul=groups["ultra"]
    m=n*4
    lines=[f"| {n} jobs | **All tokens/job** | **Credits/job** | Tokens/handover | Wakes/job | Right | Facts lost | Seconds/job |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for arm,s in groups.items():
        lines.append(f'| {TITLE[arm]} | {billed(arm)[0]:,.1f} | {billed(arm)[1]:.4f} | {s[NAMES[0]]/m:.3f} | {s["wakes"]/n:.2f} | {s["done"]}/{n} | {s["lost"]} | {s["seconds"]/n:.1f} |')
    lines+=["",f'WJNscript used **{main["cli"]/normal["cli"]:.2%}** of normal client tokens and **{main["credits"]/normal["credits"]:.2%}** of estimated normal credits. Its new message traffic was **{main[NAMES[0]]/ul[NAMES[0]]:.2%}** of ultra. Correct jobs numbered **{main["done"]} versus {normal["done"]}**.',
            "",f'The four gates were client tokens ≤50%, estimated credits ≤50%, handover tokens ≤10% of ultra and accuracy at least normal. '+("All four held in this sample." if all(data["bar"].values()) else "Missed gates include "+", ".join(k for k,v in data["bar"].items() if not v)+"."),
            "",f'Each job has four required handovers before automation, two mechanical and two private. Per-handover figures divide by {m}, even when a script does the work. Wakes count every model request, including a resumed thread. Time is the sum of CLI round trips per job, including waits. Calls across jobs overlapped. Local file processing and simulated scheduling ticks are outside this clock.']
    if stage=="dev":
        lines=lines[:2+len(groups)]+["","Job 11 has interrupted billing for brief and WJNscript. Those two billing averages use the eleven complete jobs each. All twelve grades, message counts and wakes stand. No gate is evaluated here. Partial client totals below omit one unreported turn in each affected arm."]+lines[-2:]
    return lines
def render(stage):
    data=get(D/stage/"counts.json")
    assert data==json.loads(json.dumps(summarize(stage)))
    n=12 if stage=="dev" else 20
    groups=data["total"];f=data["finite"]["total"]
    a=groups["bundle"]
    lines=summary(stage)
    lines+=["","## Total receipts","","| Method | Input | Cached within input | Output | Client total | Estimated credits | Wakes | New threads | Seconds |","|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k,v in groups.items():
        lines.append(f'| {TITLE[k]} | {v["input"]:,} | {v["cached"]:,} | {v["output"]:,} | {v["cli"]:,} | {v["credits"]:.5f} | {v["wakes"]} | {v["starts"]} | {v["seconds"]:.1f} |')
    lines+=["","Client tokens include the full model input and output, including cached context and reasoning. Credits are estimates at 50 per million new input tokens, 2.5 per million cached and 250 per million output. No cache writes were reported. Cache hits can change the ordering. See the [rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).",
            "","## New message content","","| Method | Written | Read | Actual deliveries | Both per delivery | Style or book | Visible exchange | Questions | Refused | Bin errors | Failed holds |","|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k,v in groups.items():
        lines.append(f'| {TITLE[k]} | {v["written"]} | {v["read"]} | {v["deliveries"]} | {v[NAMES[0]]/v["deliveries"]:.3f} | {v["instructions"]:,} | {v["exchange"]:,} | {v["asked"]} | {v["refused"]} | {v["misfiled"]} | {v["holds"]} |')
    lines+=["","An actual delivery is a nonempty incoming message, including operator notices. Written attempts include refused content. This denominator is descriptive because different arms remove different work. Visible exchange sums newly supplied instructions, prompts and responses. It excludes client framing and prior context replays. A question means a transmitted question mark. No answer retries or optional downloads were made.",
            "","## Model-facing tokens on four counters","","| Counter | Normal | Brief | Ultra | WJNscript | Share of ultra | Exact zero-error floor | Measured/floor |","|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name in NAMES:
        lines.append(f'| {name} | {groups["normal"][name]} | {groups["brief"][name]} | {groups["ultra"][name]} | {a[name]} | {a[name]/groups["ultra"][name]:.2%} | {f[name]} | {a[name]/f[name]:.4f} |')
    lines+=["",f'{f["batches"]} required decision windows plus {f["G"]} literal operator tokens give {f[NAMES[0]]} o200k tokens, or {f[NAMES[0]]/(4*n):.4f} per original handover. A through P each cost one token everywhere. The digits 123 together cost 1, 1, 3 and 1. The exhaustive check covered {f["worlds"]} job and choice combinations. The floor applies to correct, self-delimiting decisions in the [specified channel](../PROOF.md). Equal length does not imply correct decisions.',
            "","## Setup and break-even","","| Method | One initial prefix | Pair | Handovers to cover the two books relative to this method |","|---|---:|---:|---:|"]
    for k,sz in zip(ARMS[:3],[0,ct(intro("brief"))[0],get(D/"ultra.json")["counts"][0]]):
        diff=2*(ct(guide(2))[0]-sz)
        gain=groups[k][NAMES[0]]-a[NAMES[0]]
        h="No premium" if diff<=0 else "Never" if gain<=0 else str((diff*n*4+gain-1)//gain)
        lines.append(f"| {TITLE[k]} | {sz} | {2*sz} | {h} |")
    lines+=["",f'WJNscript has {ct(guide(2))[0]} tokens for two sheets and {ct(guide(1))[0]} for one. Break-even assumes two peers retain a two-sheet book, compared with the same two peers retaining their alternative style once. It uses the observed average saving per original handover. The actual roles, repeated starts and cached prompts are all charged above.',
            "","## Failure ledger","","| Job | Method | Wrong register fields | Missing or wrong selections | Wrong bins | Missed holds | Refused |","|---|---|---:|---:|---:|---:|---:|"]
    failures=0
    for row in data["jobs"]:
        v=row["stats"]
        if v["done"]:continue
        failures+=1
        name=f'{row["job"]:02}-{row["arm"]}'
        lines.append(f'| [{name}](runs/{name}/record.json) | {TITLE[row["arm"]]} | {v["register_lost"]} | {v["lost"]-v["register_lost"]} | {v["misfiled"]} | {v["holds"]} | {v["refused"]} |')
    if not failures:lines.append("| None | | | | | | |")
    lines+=["","Facts lost are mismatches in eight mechanical and four private fields per job. An unreadable group loses its fields, even if an operator could repair the formatting. Misfiling and missed holds fail the job separately.",
            "","[Method](../METHOD.md) · [Job data](cases) · [Model replies](runs) · [All counts](counts.json) · [Per-job CSV](jobs.csv) · [Plain explanation](../PLAIN.md)"]
    save(D/stage/"RESULTS.md","\n".join(lines))
    buf=io.StringIO(newline="")
    fields=list(dict.fromkeys(k for r in data["jobs"] for k in r["stats"]))
    w=csv.writer(buf,lineterminator="\n")
    w.writerow(["job","arm",*fields])
    for j in data["jobs"]:
        w.writerow([j["job"],j["arm"],*(j["stats"].get(k,0) for k in fields)])
    save(D/stage/"jobs.csv",buf.getvalue())
    for arm,s in groups.items():
        for scope in ("client","exchange"):
            if scope=="client" and s.get("missing_usage"):continue
            key="cli" if scope=="client" else "exchange"
            normal=groups["normal"]
            suite=f"R9-{stage}-{scope}"
            obj=dict(who="Bobby Wu",suite=suite,program=TITLE[arm],version=suite,model="Sol",date="2026-12-28",
                counter="CLI" if scope=="client" else NAMES[0],scope=scope,grading="register, private choices, four local bins and operator holds",
                questions=n,tokens=dict(full=normal[key],short=s[key]),right=dict(full=normal["done"],short=s["done"]),
                cost=dict(unit="credits",full=round(normal["credits"],5),short=round(s["credits"],5)),replies=f"round9/{stage}/runs")
            if s.get("missing_usage"):obj["cost"]=None
            save(Path("results")/f"{suite.lower()}-{arm}-sol.json",json.dumps(obj,indent=2))
    print("\n".join(summary(stage)))
if __name__=="__main__":
    for stage in sys.argv[1:]:render(stage)
