"""Build reviewable result records and tables from saved job totals."""
from replay_round7 import *
LABEL=dict(normal="Normal",brief="Be brief",full="Caveman full",ultra="Caveman ultra",talk="WJNscript TALK",both="TALK + READ")
def fmt(x):return f"{x:,}"
def pct(x,y):return f"{x/y:.2%}" if y else "—"
def save(p,s):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_bytes((s.strip()+"\n").encode())

def csv_rows(stage,r):
    import io,csv
    out=io.StringIO(newline="")
    writer=csv.writer(out,lineterminator="\n")
    writer.writerow(["job","type","arm","correct","human_accuracy_and_clarity","key_check"]+KEYS)
    for n,job in enumerate(r["jobs"]):
        for arm,d in job.items():
            writer.writerow([n,d["kind"],arm,int(d["done"]),d["human"],int(d["key"])]+[d["counts"][k] for k in KEYS])
    save(ROOT/stage/"jobs.csv",out.getvalue())

def records(stage,result):
    suite={"dev":"R7-dev","matched":"R7-tools","fresh":"R7-new"}[stage]
    link={"dev":"round7/dev/runs","matched":"round7/matched","fresh":"round7/fresh/runs"}[stage]
    for scope in ("client","exchange"):
        field="cli" if scope=="client" else "total"
        tag=suite+"-"+scope
        ref=result["totals"]["normal"]
        for arm in ARMS:
            v=result["totals"][arm]
            doc=dict(who="Bobby Wu",suite=tag,program=LABEL[arm],version=tag,model="Sol",date="2026-12-28",
                     counter="CLI" if scope=="client" else "o200k_base",scope=scope,
                     grading="artifact checks and blind human-reply judge",questions=v["n"],
                     tokens=dict(full=ref[field],short=v[field]),right=dict(full=ref["right"],short=v["right"]),
                     cost=dict(unit="credits",full=round(ref["credits"],3),short=round(v["credits"],3)),replies=link)
            save(Path("results")/f"{tag.lower()}-{arm}-sol.json",json.dumps(doc,indent=2))
def table(stage,r):
    t=r["totals"];ul=t["ultra"]
    label={"dev":"Original development jobs","matched":"Development with the clarified inventory tool","fresh":"Frozen confirmation"}[stage]
    lines=[f"# {label}","","[Method](../METHOD.md) · [Per-job CSV](jobs.csv) · [Turn counts](result.json) · [Machine-readable records](../../results)","",
           "## Whole jobs","","| Approach | Right | CLI total | Versus normal | Credits | Read | Written | Exchange | Calls | Asked back |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for arm,d in t.items():
        lines.append(f'| {LABEL[arm]} | {d["right"]}/{d["n"]} | {d["cli"]:,} | {pct(d["cli"],t["normal"]["cli"])} | {d["credits"]:.3f} | {d["read"]:,} | {d["written"]:,} | {d["total"]:,} | {d["calls"]} | {d["asks"]} |')
    lines+=["","Exchange counts visible inputs and outputs on o200k_base. CLI totals count all reported inputs and outputs. Read includes the instruction in each fresh context, project files, board entries and previous turns supplied again. Costs use the [standard Codex rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).","",
        "| Approach | Uncached | Cached | Generated | Reported reasoning | Approx. startup tokens | Startup credit share¹ | Artifact writing² | Source reads | Paste |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for arm,d in t.items():
        lines.append(f'| {LABEL[arm]} | {d["fresh"]:,} | {d["cached"]:,} | {d["generated"]:,} | {d["reasoning"]:,} | {d["start"]:,} | {pct(d["startup_min"],d["credits"])}–{pct(d["startup_max"],d["credits"])} | {d["artifact"]:,} | {d["source"]:,} | {d["paste"]:,} |')
    lines+=["","¹ The CLI did not identify which input tokens were cached. The range assigns as many cached tokens as possible to overhead or to the visible prompt, per turn. Estimated overhead includes client instructions, framing and counter differences.",
        "","² Artifact writing includes proposed and final configuration lines. It overlaps communication when a draft is reviewed. Reasoning tokens are a subset of generated tokens. A zero does not establish absence of reasoning.","",
        "## Agent communication","","| Approach | Orders, messages and retrieval | Share of ultra | Without style paste | Replies written³ | Received on board | Nonempty sends | Quiet | Words per send | Opens |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for arm,d in t.items():
        lines.append(f'| {LABEL[arm]} | {d["strict"]:,} | {pct(d["strict"],ul["strict"])} | {d["raw"]:,} | {d["direct"]:,} | {d["board"]:,} | {d["nonempty"]} | {d["quiet"]} | {d["words"]/max(1,d["nonempty"]):.2f} | {d["lookups"]} |')
    lines+=["","³ Includes preliminary text and the transport representation of an empty reply. The coordination total includes all role orders, message writing, every prior response supplied again, shared board reads, lookup replies and style instructions in the three team job types. Project source reads are charged in the whole job. See the sensitivity check below.",""]
    for arm in ("talk","both"):
        d=t[arm]
        ratios=[(row[arm]["counts"]["strict"],row["ultra"]["counts"]["strict"]) for row in r["jobs"] if row[arm]["kind"] in KINDS[:3]]
        lines.append(f'- {LABEL[arm]} met the tenth target on {sum(10*x<=y for x,y in ratios)} of {len(ratios)} team jobs. Removing style prompts from both sides leaves {pct(d["raw"],ul["raw"])} of ultra. Including all project-file reads in communication gives {pct(d["including_files"],ul["including_files"])} of ultra. Coordination was {pct(d["strict"],d["cli"])} of all reported job tokens.')
    lines+=["","## By workflow","","| Workflow | Approach | Done | CLI total | Exchange | Written | Asks |","|---|---|---:|---:|---:|---:|---:|"]
    for k,group in r["by_kind"].items():
        for arm,d in group.items():
            lines.append(f'| {k} | {LABEL[arm]} | {d["right"]}/{d["n"]} | {d["cli"]:,} | {d["total"]:,} | {d["written"]:,} | {d["asks"]} |')
    lines+=["","## Each project","","Each cell is total CLI tokens. An × means the job failed. The JSON file has every input, output and cost count by job, including tokens for each repeated read.","",
        "| Job | "+" | ".join(LABEL.values())+" |","|---|"+"---:|"*6]
    for j,row in enumerate(r["jobs"]):
        lines.append(f'| {j:02} {row["normal"]["kind"]} | '+" | ".join(f'{v["counts"]["cli"]:,}'+("" if v["done"] else " ×") for v in row.values())+" |")
    lines+=["","## Fixed gates","","| Approach | Accuracy | Person | Tenth overall | Tenth every job | Cheapest exchange | Fewest CLI tokens |","|---|---|---|---|---|---|---|"]
    for arm,d in r["checks"].items():
        lines.append("| "+LABEL[arm]+" | "+" | ".join("yes" if d[x] else "no" for x in ("accuracy","human","talk","every","exchange","client"))+" |")
    if stage=="matched":lines+=["","Only the solo workflow was rerun with a clarification that the host executes the request. [Original receipts](../dev/runs) · [Replacement solo receipts](../tools/runs). All other rows are shared with development. These are paired diagnostic views of the same projects."]
    if stage=="dev":lines+=["","Two solo attempts returned multiple messages that the early recorder rejected. We lack usage for those aborted attempts. Only complete recorded runs enter this table. See the [separately recorded tool check](../matched/RESULTS.md)."]
    return "\n".join(lines)
if __name__=="__main__":
    for stage in sys.argv[1:]:
        result=get(ROOT/stage/"result.json")
        assert build(stage,result)==result
        records(stage,result)
        csv_rows(stage,result)
        save(ROOT/stage/"RESULTS.md",table(stage,result))
