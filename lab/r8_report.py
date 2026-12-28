"""Static R8 scorecards. Frozen receipts are immutable."""
from replay_round8 import *
from r8_local import run,ALERT
from pathlib import Path
import csv,io
TITLES={"normal":"Normal","brief":"Be brief","ultra":"Caveman ultra","relay":"WJNscript 8","local":"Both forms local"}
def save(p,text):
    p=Path(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes((text.strip()+"\n").encode())

def verify_local(stage):
    data=get(D/stage/"local.json")
    for i,t in enumerate(data["jobs"],1):
        rows,u,ok=run(stage,i)
        assert int(ok)==t["done"] and len(u)==t["wakes"]
        assert t["cli"]==sum(x["usage"]["input_tokens"]+x["usage"]["output_tokens"] for x in u)
        assert t["credits"]==sum(credits("Sol",x["usage"]) for x in u)
        assert t["written"]==0 and t["read"]==t["reads"][NAMES[0]]
    assert data["summary"]=={k:sum(t[k] for t in data["jobs"]) for k in data["summary"]}
    return data
def show(stage):
    result=get(D/stage/"result.json")
    assert build(stage,result)==result
    local=verify_local(stage)
    s={**result["summary"],"local":local["summary"]}
    n=result["planned"];jobs=n//2
    comp=result["comparison"]
    main=comp[NAMES[0]]
    floor=main["bound"]["both"]
    literal=main["bound"]["mandatory"]
    base=main["ultra"]["both"]
    lines=["# "+("Frozen confirmation" if stage=="new" else "Development race"),"",
           "| Method | Written | Read | Tokens per handover | Share of ultra | Jobs right |",
           "|---|---:|---:|---:|---:|---:|"]
    for a,t in s.items():
        length=t["written"]+t["read"]
        lines.append(f'| {TITLES[a]} | {t["written"]:,} | {t["read"]:,} | {length/n:.3f} | {length/base:.2%} | {t["done"]}/{jobs} |')
    lines+= [f'| Private prefix minimum | {n} | {n+literal} | {floor/n:.3f} | {floor/base:.2%} | Theorem |',
             f'| Local minimum | 0 | {literal} | {literal/n:.3f} | {literal/base:.2%} | Theorem |',"",
             f'o200k_base. Each of {jobs} jobs requires two decisions. Divide by {n} handover opportunities, excluding public intake and closure. The local arm delivers only {s["local"]["delivered"]} mandatory notices, averaging {literal/s["local"]["delivered"]:.2f} tokens per actual notice. Its zero selection cost requires access to signed records and routing sheets at the two endpoints. It cannot replace a private assessment.',
             "","## Whole jobs","",
             "| Method | Deliveries | Model calls | Ask-backs | Style or codebook read | Full exchange | CLI total | Credits | Sum seconds¹ |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for a,t in s.items():
        secs=t.get("seconds",sum(x["seconds"] for i in range(1,jobs+1) for x in run(stage,i)[1]))
        lines.append(f'| {TITLES[a]} | {t["delivered"]} | {t["wakes"]} | {t["asked"]} | {t["instructions"]:,} | {t["exchange"]:,} | {t["cli"]:,} | {t["credits"]:.3f} | {secs:.1f} |')
    lines+=["","¹ Sum of model round trips, which overlapped and include rate-limit waits. Local processing is outside the timer. A model call is one fresh invocation. An ask-back is a transmitted question mark. There is no answer retry. CLI totals include startup, all inputs and all outputs. Credits are estimates at [standard Sol rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) of 50, 2.5 and 250 per million uncached input, cached input and output tokens. Receipt timing and cache effects vary.",
        "","## Payback if instructions persist","",
        "| Alternative | One copy | Two agents | First handover count paying for the extra book² |",
        "|---|---:|---:|---:|"]
    sizes={a:result["jobs"][0][a]["turns"][0]["sizes"][NAMES[0]]["instruction"] for a in ARMS}
    for a in ARMS:
        extra=2*(sizes["relay"]-sizes[a])
        saved=main[a]["both"]-main["relay"]["both"]
        when=("No premium" if extra<=0 else "Never" if saved<=0 else str((extra*n+saved-1)//saved))
        lines.append(f"| {TITLES[a]} | {sizes[a]} | {2*sizes[a]} | {when} |")
    lines+=["","² Relative to WJNscript 8 at the observed mean difference per handover. This is token amortization, ignoring cache prices and assuming the two agents can each retain one copy. In the actual experiment the prefix was charged on every fresh turn. Fixed job instructions, role directions, private evidence, local actions and table reads enter the whole exchange. No setup charge is removed from the CLI column.",
        "","## Tokenizer and bound checks","",
        "| Counter | Normal | Brief | Ultra | Relay | Private minimum | Relay / minimum | Local | Local / ultra |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for key,v in comp.items():
        l=sum(t["reads"][key] for t in local["jobs"])
        assert l==v["bound"]["mandatory"]
        vals=" | ".join(f'{v[a]["both"]/n:.3f}' for a in [*ARMS,"bound"])
        lines.append(f'| {key} | {vals} | {v["relay"]["both"]/v["bound"]["both"]:.4f} | {l/n:.3f} | {l/v["ultra"]["both"]:.2%} |')
    lines+=["","## Isolated mechanisms","",
        "A deterministic replay of the same correct records. Plain transmits one status sentence group per step and one English selection per field. Every other row switches just the named feature unless explicitly combined. The count includes literal notices. Read and write counts refer to model-facing pieces, not to network packets. No model calls or reliability claims are added here.","",
        "| Change | Written | Read | Total | Saved vs plain |","|---|---:|---:|---:|---:|"]
    ab=get(D/stage/"ablation.json")
    for a,t in ab.items():
        total=t["written"]+t["read"]
        lines.append(f'| {a} | {t["written"]:,} | {t["read"]:,} | {total:,} | {ab["plain"]["written"]+ab["plain"]["read"]-total:,} |')
    lines+=["","Collect lets the script originate status. Dispatch consumes it locally. Book gives each field a digit. State transmits changed status fields only. Guess uses a free end marker for a correct first-choice forecast. Batch joins three findings. Both scripts combines collection and dispatch. Prefix combines all but free-end guessing. Framed adds it back at the bundle level. Empty frames here are a counterfactual available only with a reliable, free end marker. The live parser refuses missing codes.",
        "","[Full token and outcome data](result.json) · [Local-path data](local.json) · [Per-job CSV](jobs.csv) · [Logged turns](runs) · [Protocol](../METHOD.md) · [Proof](../../PROOF.md)"]
    save(D/stage/"RESULTS.md","\n".join(lines))
    out=io.StringIO(newline="");w=csv.writer(out,lineterminator="\n")
    fields="done written read delivered wakes asked instructions exchange cli credits".split()
    w.writerow(["job","arm",*fields])
    for i,j in enumerate(result["jobs"]):
        for a in s:
            t=j[a]["stats"] if a in ARMS else local["jobs"][i]
            w.writerow([job_at(stage,i+1)["label"],a,*[t[k] for k in fields]])
    save(D/stage/"jobs.csv",out.getvalue())
    for a,t in s.items():
        for scope in ("exchange","client"):
            metric="exchange" if scope=="exchange" else "cli"
            suite=f"R8-{stage}-{scope}"
            data=dict(who="Bobby Wu",suite=suite,program=TITLES[a],version=suite,model="Sol",date="2026-12-28",
                     counter="CLI" if scope=="client" else "o200k_base",scope=scope,grading="exact bin files and protocol checks",
                     questions=jobs,tokens=dict(full=s["normal"][metric],short=t[metric]),right=dict(full=s["normal"]["done"],short=t["done"]),
                     cost=dict(unit="credits",full=round(s["normal"]["credits"],3),short=round(t["credits"],3)),
                     replies=f"round8/{stage}/runs")
            save(Path("results")/f"{suite.lower()}-{a}-sol.json",json.dumps(data,indent=2))
    print(stage,"verified",jobs,"jobs",n,"handovers")
if __name__=="__main__":
    for s in sys.argv[1:]:show(s)
