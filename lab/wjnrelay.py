"""Strict WJNscript relay. File transforms only. Never executes orders or infers approval."""
from pathlib import Path
import argparse,json,re,sys

KINDS={"warning","prohibition","permission","doubt","irreversible","human"}
def require(test,reason):
    if not test:raise ValueError(reason)
def exact(obj,fields):
    require(type(obj) is dict and set(obj)==set(fields.split()),"missing or unexpected field")
def unique(pairs):
    require(len(dict(pairs))==len(pairs),"duplicate field")
    return dict(pairs)
def parse(s):return json.loads(s,object_pairs_hook=unique)
def bits(code):
    require(type(code) is str and re.fullmatch("[0-7]",code),"expected one digit from 0 to 7")
    return tuple(int(c) for c in format(int(code),"03b"))
def symbol(values):
    require(len(values)==3 and all(type(x) is int and x in (0,1) for x in values),"three binary findings required")
    return str(4*values[0]+2*values[1]+values[2])
def safe_name(v):
    require(type(v) is str and re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,40}",v),"invalid record name")
    return v
def notices(xs):
    require(type(xs) is list,"notice array required")
    lines=[]
    for obj in xs:
        exact(obj,"kind sentence")
        require(obj["kind"] in KINDS,"unknown notice")
        s=obj["sentence"]
        require(type(s) is str and len(s.split())>=3 and s[0].isupper() and s[-1] in ".?!" and
                s==s.strip() and s.isprintable(),"complete single-line sentence required")
        lines.append(s+"\n")
    return "".join(lines)
def describe(pairs,c):
    require(type(pairs) is list and len(pairs)==3,"three ordered pairs required")
    opts=[]
    for pair,n in zip(pairs,bits(c)):
        require(type(pair) is list and len(pair)==2 and pair[0]!=pair[1],"two different names required")
        opts.append([safe_name(x) for x in pair][n])
    return "The three selected records, in order, are "+", ".join(opts[:2])+" and "+opts[2]+"."

def collect(state):
    exact(state,"file line test exit count elapsed_ms")
    require(type(state["file"]) is str and re.fullmatch(r"[a-zA-Z0-9_.-]+",state["file"]),"invalid file label")
    safe_name(state["test"])
    for name in ("line","exit","count","elapsed_ms"):
        require(type(state[name]) is int and 0<=state[name]<=10**9,"invalid measurement")
    require(state["line"]>0,"expected positive line number")
    return ("The change is in {file} at line {line}. Test {test} exited with status {exit} "
            "after {elapsed_ms} milliseconds and checked {count} records.").format(**state)
def relay(packet):
    exact(packet,"id prior observations notices kind choices code")
    safe_name(packet["id"])
    public=collect(packet["observations"])
    literal=notices(packet["notices"])
    if packet["kind"]=="check":
        require(packet["code"] is None and packet["choices"]==[],"checks cannot contain selections")
        failed=packet["observations"]["exit"]!=0
        require(not failed or any(x["kind"]=="warning" for x in packet["notices"]),"failure needs a full warning")
        route="hold" if failed or literal else "next"
        sentence="The check is on hold." if route=="hold" else "The prescribed local check is complete."
        payload=literal
    elif packet["kind"]=="review":
        require(packet["observations"]["exit"]==0 or any(x["kind"]=="warning" for x in packet["notices"]),"missing warning")
        sentence=describe(packet["choices"],packet["code"])
        route="review"
        payload=literal+packet["code"]
    else:raise ValueError("unknown kind")
    return dict(packet=packet,route=route,deliver=payload,full=public+"\n"+literal+sentence)
def transcript(packets):
    require(type(packets) is list and packets,"nonempty ordered packet list required")
    seen=set()
    previous=None; records=[]
    for p in packets:
        r=relay(p)
        require(p["id"] not in seen and p["prior"]==previous,"state mismatch. Request the complete chain.")
        seen.add(p["id"]);previous=p["id"]
        records.append(r)
    return records
def cli(args):
    ap=argparse.ArgumentParser(prog="wjnscript")
    ap.add_argument("mode",choices=("relay","explain"))
    ap.add_argument("file",type=Path)
    ap.add_argument("--log",type=Path)
    opt=ap.parse_args(args)
    try:
        data=parse(opt.file.read_text(encoding="utf8"))
        if opt.mode=="relay":
            if opt.log is None:ap.error("--log required")
            rows=transcript(data)
            with opt.log.open("x",encoding="utf8",newline="\n") as f:json.dump(rows,f,ensure_ascii=False,indent=2)
            print(json.dumps([dict(id=r["packet"]["id"],route=r["route"],deliver=r["deliver"]) for r in rows],ensure_ascii=False))
        else:
            require(opt.log is None and type(data) is list,"expected a relay log")
            rows=transcript([r["packet"] for r in data])
            require(data==rows,"inconsistent log")
            for r in rows:print(r["packet"]["id"]+"\n"+r["full"])
        return 0
    except (OSError,KeyError,TypeError,ValueError,IndexError) as e:
        print("Refused:",e,file=sys.stderr)
        return 1
if __name__=="__main__":sys.exit(cli(sys.argv[1:]))
