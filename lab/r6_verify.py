"""Slow independent cross-check of the incremental projection on a small log.
This refits the selector for every mutation. Runtime is approximately quadratic.
"""
import re, argparse,json
from pathlib import Path
from collections import Counter
from wjnaudit import TOKEN,kind,render

def verify(text,task=""):
    data=text.splitlines(keepends=True)
    baseline=render(text,task)
    gaps=[(int(a),int(b),parts) for a,b,parts in re.findall(
        r"(?m)^\[gaps within L(\d+)-(\d+), \d+ omitted: (.*)\]$",baseline)]
    visible=set()
    for a,b in re.findall(r"(?m)^\[L(\d+)-(\d+)\]$",baseline):
        visible.update(range(int(a),int(b)+1))
    summary=Counter()
    for j,row in enumerate(data,1):
        for t in TOKEN.finditer(row):
            k=kind(t[0])
            summary["probes"]+=1
            # In-range substitutions where possible exercise invisible changes.
            alts={"word":("Foo","Bar"),"number":("5","4"),"time":("2002-05-04","2001-02-01"),
                  "state":("open","closed")}[k]
            changed=next(v for v in alts if v!=t[0])
            data[j-1]=row[:t.start()]+changed+row[t.end():]
            different=render("".join(data),task)!=baseline
            data[j-1]=row
            if different:
                summary["different"]+=1
            elif j not in visible and any(a<=j<=b and re.search(r"\b"+k+r" \d+ ",p) for a,b,p in gaps):
                summary["unchanged_but_named"]+=1
            else:
                summary["silent"]+=1
    return {k:summary[k] for k in ("probes","different","unchanged_but_named","silent")}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path,nargs="?",default=Path("example.log.txt"))
    p.add_argument("--task",default="")
    args=p.parse_args()
    print(json.dumps(verify(args.file.read_bytes().decode(),args.task)))
