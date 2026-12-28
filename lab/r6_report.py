"""Make the public scorecards from verified receipts."""
from replay_round6 import *

def pct(x,y):return f"{x/y:.2%}"
def document(result):
    cases=result["cases"]
    r=result["results"]
    lines=["# How much can we omit without losing decisions?","",
        ("**Passed.**" if result["passed"] else "**Missed the target.**")+
        " Each reader must lose at most two correct answers out of 200, spend at most 20% of the full exchange on each counter and reduce the CLI total. The two sets of five jobs below are descriptive breakdowns. The decision uses all ten.","",
        "| Histories | Reader | Right, full → audit | Exchange, full → audit¹ | Kept | CLI kept | Credits² |",
        "|---|---|---:|---:|---:|---:|---:|"]
    for group,title in [("results","All ten"),("lower","Less repetitive"),("higher","More repetitive")]:
        for m,v in result[group].items():
            x,y=v["full"],v["audit"]
            lines.append(f'| {title} | {m} | {x["right"]} → {y["right"]} | {x["tokens"][0]:,} → {y["tokens"][0]:,} | {pct(y["tokens"][0],x["tokens"][0])} | {pct(y["provider"],x["provider"])} | {x["credits"]:.2f} → {y["credits"]:.2f} |')
    lines+=["","¹ o200k_base includes instructions, view or full history, questions, every reply, lookup request text, supporting evidence and follow-up prompt. The question-specific retrieval uses one extra call per affected history, with only the flagged questions answered again. Other answers cannot change. The CLI also reports its own context. Each group has 100 questions per reader.",
        "","² Credit estimates use reported cache hits. See the [Codex rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business). Per million fresh input, cached input and output tokens respectively we applied 50, 2.5 and 250 for Sol and 200, 10 and 1,000 for Astra. Cache hits are counted once. Benchmark writing and grading are outside each arm. These are estimates for the reader calls only.","",
        "## Decisions","",
        "| Reader | Version | Actions | Joins | Paraphrases | Absent | First move | Blank |",
        "|---|---|---:|---:|---:|---:|---:|---:|"]
    for m in MODELS:
        for a in ARMS:
            d=r[m][a]
            lines.append(f'| {m} | {a} | '+" | ".join(str(k) for k in d["by_kind"].values())+f' | {d["first"]} | {d["blank"]} |')
    lines+=["","Fifty questions of each kind. Ten first moves. Answers use question IDs, so an omitted answer has no effect on any later score.",""]
    for m in MODELS:
        p=r[m]["paired"]
        lines.append(f'- {m} got {p["11"]} right in both versions, lost {p["10"]}, gained {p["01"]} and missed {p["00"]} in both.')
    lines+=["","## All requests","",
        "| Reader | Counter | Full | Audit | Kept |","|---|---|---:|---:|---:|"]
    for m in MODELS:
        for name,x,y in zip(NAMES,r[m]["full"]["tokens"],r[m]["audit"]["tokens"]):
            lines.append(f"| {m} | {name} | {x:,} | {y:,} | {pct(y,x)} |")
    lines+=["","| Reader | Version | Fresh | Cached | Output | Total CLI | Follow-up questions / calls | Follow-up exchange¹ | Median s | Local prep s, all jobs |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for m in MODELS:
        for a in ARMS:
            d=r[m][a]
            u=d["usage"]
            k=u["cached_input_tokens"]
            lines.append(f'| {m} | {a} | {u["input_tokens"]-k:,} | {k:,} | {u["output_tokens"]:,} | {d["provider"]:,} | {d["lookups"]} / {d["extra_requests"]} | {d["extra_tokens"]:,} | {d["median"]:.2f} | {d["prep"]:.2f} |')
    lines+=["","Times include local preparation and each reader's CLI round trips, including any internal retries. Jobs overlapped. The full and short versions used separate fresh calls.","",
        "## How repetitive were the histories?","",
        "| Job | Template bytes | Added tokens¹ | Repeated 12-word windows | Text alone¹ | Inserted rows missing | Sol /20 | Astra /20 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for c in cases:
        x,y=[t[0] for t in c["bodies"]]
        scores=" | ".join(" → ".join(str(sum(c["scores"][m][a])) for a in ARMS) for m in MODELS)
        lines.append(f'| {c["topic"]} | {pct(c["bulk_bytes"],c["raw_bytes"])} | {pct(x-c["base"][0],x)} | {c["repeated12"]:.1%} | {x:,} → {y:,} | {c["missing"]}/{c["inserted"]} | {scores} |')
    stats=sum((Counter(c["probes"]) for c in cases),Counter())
    lines+=["",f'The first five jobs have at most 60% routine material by source bytes and incremental o200k tokens. Added tokens measure the difference with the template rows removed. Repeated windows count case-folded twelve-word sequences after their first occurrence. Serial numbers make that a much lower estimate. The texts alone total {sum(c["bodies"][0][0] for c in cases):,} → {sum(c["bodies"][1][0] for c in cases):,}.',
        "",f'The audit probed {stats["probes"]:,} occurrences. It identified {stats["hidden"]:,} hidden occurrences and named {stats["named"]:,} through typed range summaries. The replay verified all {stats["protected"]:,} flagged source lines with multiplicity. The audit reports omissions. It cannot reconstruct each value from a range. The original files remain readable.',
        "","## Inspect the changes","",
        "| Job | Sol lost | Sol gained | Astra lost | Astra gained |","|---|---|---|---|---|"]
    for c in cases:
        cells=[", ".join(str(j) for j,p in enumerate(zip(c["scores"][m]["full"],c["scores"][m]["audit"]),1) if p==target)
               for m in MODELS for target in ((1,0),(0,1))]
        lines.append("| "+c["topic"]+" | "+" | ".join(cells)+" |")
    lines+=["","## Study design","",
        "See the [precommitment](FREEZE.md), [previous loss audit](LOSSES.md), [case generator](../r6_cases.py) and [reader protocol](../r6_read.py). Sol wrote ten fictional histories and their keys without access to the program. Additional independent writing calls supplied four substantial documents per lower-repetition job. These documents are background reading. The writers of the core tasks did not see them, so the quiz does not directly test recall of those documents. This makes the subset easier to filter than a history where any paragraph can matter.",
        "",
        "The filter sees the questions without the keys. Two readers answer all 20 questions per job, alternating which version comes first. Only an explicit request for omitted evidence triggers a lookup. A separate Astra call grades the deduplicated responses in shuffled order without labels, with the key and rationale. A single model grade per question has uncertainty. These synthetic examples cannot establish a universal savings rate.",
        "",
        "From the project root run @@python replay_round6.py@@ offline or use @@--count@@ with the [counter dependencies](../BENCHMARK.md). Both versions verify input digests, reconstruct all ten jobs and check archive recovery, the numbered responses and totals. [Recorded usage and answers](answers) · [All results](result.json)."]
    return "\n".join(lines).replace("@@",chr(96))+"\n"
def graphic(result):
    r=result["results"]
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 310" role="img" aria-labelledby="title desc">',
         '<title id="title">Reading cost and decisions on 10 synthetic jobs</title>',
         '<desc id="desc">Each blue bar is total CLI tokens relative to full reading. Each green bar is the exchange alone relative to its own full baseline.</desc>',
         '<rect width="880" height="310" rx="16" fill="#112632"/>',
         '<g font-family="system-ui,sans-serif" fill="#fff">',
         '<text x="32" y="42" font-size="23" font-weight="bold">Tokens kept per 100 read in full</text>',
         '<text x="848" y="41" text-anchor="end" font-size="15" fill="#b4ced9">10 histories · 200 decisions</text>']
    for j,m in enumerate(MODELS):
        y=86+j*107
        a,b=r[m]["full"],r[m]["audit"]
        svg.append(f'<text x="32" y="{y}" font-size="19" font-weight="bold">{m}</text>')
        svg.append(f'<text x="32" y="{y+25}" font-size="15">{a["right"]} → {b["right"]} right</text>')
        for label,c,ratio in [("Exchange","#57dfbc",b["tokens"][0]/a["tokens"][0]),("With CLI","#7ab7ff",b["provider"]/a["provider"])]:
            svg+= [f'<text x="179" y="{y}" font-size="16">{label}</text>',
                f'<rect x="291" y="{y-14}" rx="4" width="484" height="16" fill="#294957"/>',
                f'<rect x="291" y="{y-14}" rx="4" width="{484*ratio:.2f}" height="16" fill="{c}"/>',
                f'<text x="848" y="{y}" font-size="16" text-anchor="end" fill="{c}">{ratio:.1%}</text>']
            y+=32
    svg+=['<text x="32" y="283" font-size="15" fill="#b4ced9">Exchange includes the prompt and reply. The CLI also counts its own instructions and context.</text>','</g></svg>']
    return "\n".join(svg)+"\n"


if __name__=="__main__":
    result=compute(get(ROOT/"result.json"))
    (ROOT/"RESULTS.md").write_bytes(document(result).encode())
    (ROOT/"reading.svg").write_bytes(graphic(result).encode())
