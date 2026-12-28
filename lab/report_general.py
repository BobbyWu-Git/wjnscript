"""Combine frozen text, responses and session reads in one reproducible analysis."""
import html,json,sys
from pathlib import Path
from render import *
from sessions import add
from acting import score,MODELS
S=json.loads((B/"sessions.json").read_text())
def session(m,method="indexed"):return add(*S[m][method])
def values(m):
    row=dict(tokens=summary(m),legend=counts(legend(m)),batch=add(*(counts(legend(m)+"\n".join(block(m,n))) for n in range(6))),
             practice=counts(legend(m)+"\n".join(allrows(m)[:20])),check=counts(legend(m)+"\n".join(allrows(m)[20:])),
             session={k:session(m,k) for k in S[m]},scores={})
    for model in MODELS:
        try:
            hit,right,points,raw,issues=score(model,m)
            row["scores"][model]=dict(by_probe=hit,correct=right,weighted=points,reported=raw,format=issues)
        except FileNotFoundError:pass
    return row

def write_report(label,modes):
    out={m:values(m) for m in modes}
    (B/(label+".json")).write_text(json.dumps(out,indent=1)+"\n")
    content=["# WJNscript · "+label,"","Costs include the format legend once for 30 handovers. Four public token counters and three readers. Correct answers out of 150, followed by weighted points out of 210. A dash indicates size screening only. Claude input is the sum of reported fresh, cache creation and cache read tokens for six blind quizzes including the harness. Session costs total both agents' new reads over ten 30-message runs on o200k_base. All arms get the same indexed channel in the last column.","","| Form | o200k | cl100k | Qwen | DeepSeek | Sol | Astra | Haiku | Claude input | Indexed |","|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for m,x in out.items():
        row=[m,*x["tokens"]]
        for model in MODELS:
            v=x["scores"].get(model)
            row.append(f"{v['correct']} / {v['weighted']}" if v else "—")
        row.extend([x["scores"].get("Haiku",{}).get("reported","—"),x["session"]["indexed"][0]])
        content.append("| "+" | ".join(map(str,row))+" |")
    content+=["","## Full resends versus changes only","","| Form | Full resend | Changed slots | Reused bodies | After losing state |","|---|---:|---:|---:|---:|"]
    for m in modes:
        r=S[m]
        content.append("| "+m+" | "+" | ".join(str(session(m,kind)[0]) if kind in r else "—" for kind in ["full","delta","indexed","recover"])+" |")
    content+=["","## Case 01 in every form","","The same export defect, evidence and routing decision. Scroll the table sideways for each encoding.","","| "+" | ".join(modes)+" |","|"+"---|"*len(modes),"| "+" | ".join(allrows(m)[0].replace("|","&#124;").replace("\n","<br>").replace("<=","&lt;=") for m in modes)+" |"]
    (B/(label+".md")).write_text("\n".join(content)+"\n",encoding="utf8")
    tiles="".join("<section><h2>"+html.escape(m)+" <small>"+str(counts(allrows(m)[0])[0])+" tokens</small></h2><pre>"+html.escape(allrows(m)[0])+"</pre></section>" for m in modes)
    (B/(label+".html")).write_text("""<!doctype html><html lang="en"><meta charset="utf-8"><title>WJNscript | One handover</title>
    <style>body{font:16px system-ui;background:#f5f5f2;color:#1b2c32;margin:2rem}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,365px),1fr));gap:16px}section{padding:18px;background:white;border-top:4px solid #047973}h2{font-size:18px;margin:0}small{float:right;color:#526467}pre{font:14px/1.58 monospace;white-space:pre-wrap;overflow-wrap:anywhere}</style>
    <h1>WJNscript / One handover</h1><p>Atlas export investigation · o200k_base payload alone · shared legends charged in the full table</p><main>"""+tiles+"</main></html>",encoding="utf8")
    print("\n".join(content[4:6+len(modes)]))
if __name__=="__main__":
    write_report(sys.argv[1],BASE+DESIGNS+sys.argv[2:])
