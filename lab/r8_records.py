from r8_report import *
def export():
    stage=D/"diagnostic"
    d=get(stage/"result.json")
    n=get(D/"new/result.json")
    x=n["summary"]["normal"]
    v=d["summary"]
    for key,t in d["counts"].items():
        assert t["write"]==n["comparison"][key]["bound"]["write"]
        assert t["read"]==n["comparison"][key]["bound"]["read"]==t["context_delta"]
    for scope,key in (("exchange","exchange"),("client","cli")):
        tag="R8-diagnostic-"+scope
        data=dict(who="Bobby Wu",suite=tag,program="Relay with service notice",version=tag,model="Sol",date="2026-12-28",
            counter="CLI" if scope=="client" else "o200k_base",scope=scope,grading="exact bin files and protocol checks",questions=20,
            tokens=dict(full=x[key],short=v[key]),right=dict(full=x["done"],short=v["done"]),
            cost=dict(unit="credits",full=round(x["credits"],3),short=round(v["credits"],3)),replies="round8/diagnostic/runs")
        save(Path("results")/f"r8-diagnostic-{scope}-relay-sol.json",json.dumps(data,indent=2))
    out=io.StringIO(newline="");w=csv.writer(out,lineterminator="\n")
    w.writerow(["job",*v.keys()])
    for i,j in enumerate(d["jobs"],1):
        w.writerow([i,*[j["stats"][k] for k in v]])
    save(stage/"jobs.csv",out.getvalue())
if __name__=="__main__":export()
