"""Rebuild the candidate views, exact requests, paired costs and latency from raw replies."""
import statistics,json,sys
from context_grade import *
from context_stress import *
from wjnfold import *
from counters import counts,NAMES

def timing(m,i,mode):
    data=get(m,i,mode)
    return sum(data.get(k,0) for k in ("seconds","view_seconds","build_seconds","fetch_seconds"))

def complete(m,i,mode):
    doc,details_=item(m,i,mode)
    d=get(m,i,mode)
    msg=(SELECT if mode=="select" else INSTR)+doc
    if "batch" in d:
        j=d["batch"]
        if i!=j:return (0,)*4,(0,)*4
        intro="Two unrelated assignments. Apply these instructions independently. Instead of one, return TWO JSON arrays, one on each line, without headings. Do not carry answers or evidence from one to the other.\n"
        msg=intro+(SELECT if mode=="select" else INSTR)+"\nAssignment A\n"+doc+"\nAssignment B\n"+item(m,j+1,mode)[0]
        d=json.loads((B/"answers"/f"pair-{j:02}-{mode}.json").read_text())
    assert digest(msg)==d["digest"],(m,i,mode)
    return counts(msg),counts(d["answer"])
def total(*vectors):return list(map(sum,zip(*vectors)))
def build():
    output={}
    for m in MODELS:
        rows=[]
        for i in range(1,11):
            if not (G/f"{i:02}.json").exists():continue
            full=get(m,i,"full");sel=get(m,i,"select");end=get(m,i,"fold")
            questions_=questions(i);g=score_case(i)
            packets={mode:complete(m,i,mode) for mode in ["full","select","fold"]}
            snippets,audit,_,_=requested(m,i)
            rec=end["requests"]
            assert [(x["term"],x["bytes"],x["empty"]) for x in rec]==[(x["term"],x["bytes"],x["empty"]) for x in audit]
            rows.append(dict(case=i,full_tokens=total(*packets["full"]),compact_tokens=total(*packets["select"],*packets["fold"]),
                  messages=packets,raw=counts(history(i)),view=counts(preview(history(i).encode())),
                  fetch_included=counts(snippets),lookups=len(rec),empty=sum(x["empty"] for x in rec),
                  full_seconds=timing(m,i,"full"),selector_seconds=timing(m,i,"select"),answer_seconds=timing(m,i,"fold"),
                  full=g[m+"-full"],fold=g[m+"-fold"],topics=[x['type'] for x in questions_]))
        if not rows:continue
        a=total(*(r["full_tokens"] for r in rows))
        b=total(*(r["compact_tokens"] for r in rows))
        correct={mode:{topic:sum(sum(h for h,t in zip(r[mode],r['topics']) if topic==t) for r in rows) for topic in ("action","join","paraphrase","absence")} for mode in ["full","fold"]}
        times={k:round(statistics.median(r[k] for r in rows),2) for k in ["full_seconds","selector_seconds","answer_seconds"]}
        times["fold_seconds"]=round(statistics.median(r['selector_seconds']+r['answer_seconds'] for r in rows),2)
        d=dict(full_tokens=a,compact_tokens=b,lookups=sum(x['lookups'] for x in rows),empty=sum(x['empty'] for x in rows),correct=correct,medians=times,first={k:sum(x[k][0] for x in rows) for k in ('full','fold')})
        output[m]=dict(summary=d,rows=rows)
        print(m,len(rows),d,flush=True)
    return output
if __name__=="__main__":
    data=build()
    if len(data)==3 and all(len(v['rows'])==10 for v in data.values()):
        (B/"results.json").write_text(json.dumps(data,indent=1)+"\n")
