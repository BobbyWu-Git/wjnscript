"""Transparent what-if model, independent of any provider or cache policy."""
import argparse,json,math
from pathlib import Path

def run_cost(full,served,*,background,additional,extra,carry,jobs=1):
    """Full and served are aggregate one-time text tokens across jobs.
    Each document remains live at first read and for N additional requests.
    extra counts separate lookup requests across all jobs. carry is all-in.
    """
    if not all(type(x) is int and x>=0 for x in (full,served,background,additional,extra,carry,jobs)) or not jobs:
        raise ValueError("use nonnegative integers and at least one job")
    uses=additional+1
    a=uses*(jobs*background+full)
    b=uses*(jobs*background+served)+extra*carry
    advantage=full-served
    first=(extra*carry//advantage) if advantage>0 else None
    return dict(full=a,fold=b,saved=a-b,pct=round(100*(a-b)/a,3) if a else None,first_profitable_additional=first)
def observed():
    d=Path(__file__).parent/"context3"
    trial=json.loads((d/"comparison.json").read_text())
    screen=json.loads((d/"screen.json").read_text())
    from context_read import questions
    import re
    k=sum(len(set(x for q in questions(i) for x in re.findall(r"\x60([^\x60]+)\x60",q["question"]))) for i in range(1,11))
    return sum(x["context"][0] for x in trial["full"]),sum(x["context"][0] for x in trial["fold"]),len(screen),k
def matrix(background,carry,ns):
    a,b,j,k=observed()
    return [dict(n=n,**{mode:run_cost(a,b,jobs=j,background=background,additional=n,extra=w,carry=carry) for mode,w in (("inline",0),("batched",j),("separate",k))}) for n in ns]
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--background",type=int,default=100000,help="other input per ordinary request")
    p.add_argument("--carry",type=int,default=100000,help="all input charged for each additional lookup request")
    p.add_argument("--further",type=int,nargs="+",default=[0,1,3,10,30,100])
    args=p.parse_args()
    full,view,jobs,k=observed()
    print(f"Text alone: {full:,} vs {view:,} over {jobs} jobs. {k} literal searches.")
    print("Further requests | Full | Inline | One extra/job | One extra/search")
    for x in matrix(args.background,args.carry,args.further):
        print(" | ".join(f"{v:,}" for v in (x["n"],x["inline"]["full"],x["inline"]["fold"],x["batched"]["fold"],x["separate"]["fold"])))
    print("First profitable N:",{m:x[m]["first_profitable_additional"] for m in ("inline","batched","separate")})
