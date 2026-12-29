"""Secondary counterfactual only. No new inference and no change to the held-out grade."""
from r9_run import *
from r9_score import credits,ct
from wjnfile import file_locally
from r8_report import save
def sheet(j):
    return [dict(pairs=e["pairs"],bins=[list(pair) for pair in r["mapping"]]) for e,r in zip(j["events"],j["records"])]
def run_file(i):
    j=job("new",i)
    rows,log=run("new",i,"bundle")
    retained=[r for r in rows if not r["tag"].startswith("file")]
    replies=[r["wire"] for r in retained if r["tag"].startswith("review")]
    bins=sheet(j)
    manifest=dict(events=j["events"],codes=replies)
    try:
        result=file_locally(manifest,bins)
    except ValueError:
        result=dict(log=log["ledger"],filing=None)
    truth="".join(x["target"] for x in j["records"])
    correct=not log["missed_holds"] and not log["facts_lost"] and result["filing"]==truth
    # A distinct diagnostic for the original bin responses, never used in grading.
    stripped="".join("".join(r["raw"]["answer"].split()) for r in rows if r["tag"].startswith("file"))
    u=[r["raw"]["usage"] for r in retained]
    return dict(job=i,manifest=manifest,sheet=bins,output=result,truth=truth,original=log["correct"],
                normalized=not log["missed_holds"] and not log["facts_lost"] and stripped==truth,
                choices_lost=log["facts_lost"],correct=correct,wakes=len(u),
                client=sum(x["input_tokens"]+x["output_tokens"] for x in u),
                credits=sum(credits("Sol",x) for x in u),
                written=sum(ct(x)[0] for x in replies),read=sum(ct(r["incoming"])[0] for r in retained))
def main():
    data=[run_file(i) for i in range(1,21)]
    write(D/"local-replay.json",data)
    totals={k:sum(d[k] for d in data) for k in ("original","normalized","choices_lost","correct","wakes","client","credits","written","read")}
    print(totals)
    s=totals
    rows=["# If the receiving script has the filing sheet","",
          "**Secondary replay on the same twenty jobs.** The primary experiment keeps the map private to the clerk model. Here a receiving script is explicitly given that map. It never shares it with the sender. All original reviewer messages, operator replies and register checks stay fixed. No model gets a second try.",
          "",f"The original clerk completed {s['original']} jobs correctly. Removing whitespace from bin responses alone would give {s['normalized']}. With access to a local filing sheet the deterministic endpoint completed {s['correct']}. The first score remains the one used for the gate.",
          "",f"Deleting only the clerk calls from the receipt arithmetic leaves {s['wakes']} model requests, {s['client']:,} client tokens and {s['credits']:.4f} estimated credits. The remaining traffic is {s['written']} written tokens and {s['read']} read tokens. This is a counterfactual accounting calculation, not a new cache measurement. The clerk never supplies evidence to later senders.",
          "","In this alternative channel the final receiver is software. The sender still owes one token per nonempty decision window because its choices are private. There is no model read for choices, so the prefix floor is B + G. Mandatory notices still reach the operator in full. This does not apply if a person or model must exercise discretion over the filing itself.",
          "","| Job | Original | Whitespace removed | Local filing | Actual local bins | Required bins |","|---|---|---|---|---|---|"]
    for d in data:
        grade=lambda k:"right" if d[k] else "miss"
        rows.append(f'| {d["job"]} | {grade("original")} | {grade("normalized")} | {grade("correct")} | {d["output"]["filing"] or "held"} | {d["truth"]} |')
    rows+=["","[Frozen results](new/RESULTS.md) · [Replayed outputs](local-replay.json) · [Try the command](USAGE.md)"]
    save(D/"LOCAL.md","\n".join(rows))
if __name__=="__main__":main()
