"""Make a human-readable audit without sending anything outside the process."""
from replay_round4 import *
def markdown(saved):
    lines=["# Round 4 · independent notes-view comparison","",
           "The [frozen rules](FREEZE.md) apply to each reader separately. The comparison uses visible prompts, search requests, returned evidence, repeated context and answers. Model harness overhead is shown separately.",
           "", "| Reader / input | Right /200 | Actions | Joins | Paraphrases | Missing facts | First action /10 | Lookup batches | Lookups | Misses | Median seconds |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for m,row in saved["models"].items():
        for a in ("full","notes"):
            x=row[a]
            vals=[m+" "+a,x["right"],*x["by_kind"].values(),x["first"],x["fetch_batches"],x["lookups"],x["misses"],x["median_seconds"]]
            lines.append("| "+" | ".join(map(str,vals))+" |")
    lines+=["","Each question category has 50 items. Time includes local preparation, answer generation and provider retries, excluding administrative usage checks. Requests ran concurrently. Medians are observed latency, not isolated inference speed.",
            "","| Reader | Tokenizer | Full | Notes | Share retained | One fifth or less |","|---|---|---:|---:|---:|---|"]
    for m,x in saved["models"].items():
        for n,a,b in zip(NAMES,x["full"]["tokens"],x["notes"]["tokens"]):
            lines.append(f"| {m} | {n} | {a:,} | {b:,} | {100*b/a:.2f}% | {'yes' if 5*b<=a else 'no'} |")
        a=x["full"]["provider"];b=x["notes"]["provider"]
        lines.append(f"| {m} | CLI reported, incl. wrappers | {a:,} | {b:,} | {100*b/a:.2f}% | separate |")
    lines+=["","## By history","","| Case | Full body | Without historical rows | Notes body | Sol full → notes | Astra full → notes |","|---|---:|---:|---:|---:|---:|"]
    for r in saved["cases"]:
        i=r["case"]
        meta=json.loads((ROOT/"histories"/f"{i:02}.json").read_text())
        ss=[f"{sum(r['scores'][m]['full'])} → {sum(r['scores'][m]['notes'])}" for m in MODELS]
        lines.append(f"| [{r['topic']}](histories/{i:02}.txt) | {meta['full_tokens'][0]:,} | {meta['without_background'][0]:,} | {r['view'][0]:,} | "+" | ".join(ss)+" |")
    lines+=["","This last table uses o200k_base before instructions, questions, replies and fetches. The other token table is the pass test. The no-history size retains the command headers and everything about the open job.",
            "","## Reproducibility","","Run "+chr(96)+"python replay_round4.py"+chr(96)+" from the project root. It reconstructs the source cases, checks the notes code and all prompt digests, checks all byte round trips and rebuilds the grade totals from the saved answers. Add "+chr(96)+"--count"+chr(96)+" with the benchmark dependencies to retokenize. No model calls occur during replay.",
            "","The isolated writer created twelve live artifacts and four templates per job. A seeded renderer expands only closed-case reports. Their row count is selected for length before viewing any compression. No generated command ran. Four kinds of questions are shuffled except for the first action. The notes arm can request a single batch of up to 18 literal or block lookups. Every response is capped at 3,600 characters per lookup. The second call, if used, includes the entire view and questions again.",
            "","Fresh Sol and Astra sessions read each version separately with alternating order. A separate Astra context judged the shuffled distinct responses against the key without arm or model labels. This is model grading. Wording and partial credit can affect individual judgments. Original writer responses remain intact. The joinery key was corrected before testing to 1,959 mm², the difference between 9,159 and 7,200."]
    return "\n".join(lines)+"\n"
if __name__=="__main__":
    saved=json.loads((ROOT/"result.json").read_text())
    put(ROOT/"RESULTS.md",markdown(saved))
