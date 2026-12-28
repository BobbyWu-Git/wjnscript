import json,csv,hashlib,sys
from report_general import *
from recognition import results
def save():
    names=["normalSol","normalAstra","normalHaiku",*BASE,"final",*DESIGNS]
    names+=[s for s in S if s not in names and s not in ("initial","sender")]
    result={}
    rows=["# Complete scorecard","","30 messages. First four numbers include one legend per run. Reader cells show correct out of 150 followed by double-weighted points out of 210. A dash means that arm was not action tested. Session totals below use the original indexed transport for comparability, over 300 messages including sender reads. The new transport is in channel.json.","","| Form | o200k | cl100k | Qwen | DeepSeek | Sol | Astra | Haiku | Haiku actual input | Session o200k |","|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for m in names:
        if m in ("names","verbal","repeated","dedup"):continue
        row=values(m)
        row["sha256"]=hashlib.sha256((legend(m)+"\n".join(allrows(m))).encode()).hexdigest()
        result[m]=row
        cells=[m,*row["tokens"]]
        for k in MODELS:
            x=row["scores"].get(k)
            cells.append(str(x["correct"])+" / "+str(x["weighted"]) if x else "—")
        cells.extend([row["scores"].get("Haiku",{}).get("reported","—"),row["session"]["indexed"][0]])
        rows.append("| "+" | ".join(map(str,cells))+" |")
    (B/"results.json").write_text(json.dumps(result,indent=1)+"\n")
    (B/"TABLE.md").write_text("\n".join(rows)+"\n",encoding="utf8")
    print(len(result),"measured arms")
    write_report("comparison",["normalSol","normalAstra","normalHaiku",*BASE,"final"])
if __name__=="__main__":save()
