"""Post-hoc sensitivity test. These ten workloads are now known, so no new holdout claim."""
from context_stress import *
from wjnnotes import retain,FORMATS
from context_real import parse_answers
def run():
    out={}
    for i in range(1,11):
        t=history(i)
        rows=parse_answers(i)["records"]
        stats={}
        for m in ("original",*FORMATS):
            v=preview(t.encode()) if m=="original" else retain(t.encode(),m)
            stats[m]=dict(cost=counts(v),verbatim=sum(row["text"] in v for row in rows))
        out[i]=stats
    for m in ("original",*FORMATS):
        print(m,sum(row[m]["cost"][0] for row in out.values()),sum(row[m]["verbatim"] for row in out.values()))
    (B/"prose.json").write_text(json.dumps(out,indent=1)+"\n")
def read(m,i):
    f=path(m,i,"prose")
    if f.exists():return
    msg=INSTR+retain(history(i).encode())+details(i)
    started=time.monotonic()
    reply,u=ask(MODELS[m],msg)
    with f.open("x",encoding="utf8") as p:json.dump(dict(model=MODELS[m],answer=reply,digest=digest(msg),seconds=time.monotonic()-started,usage=u),p,indent=1)
    print(m,i,len(parse_array(reply)),flush=True)
if __name__=="__main__":run()
