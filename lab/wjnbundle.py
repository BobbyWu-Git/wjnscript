"""Offline two-sheet review. No model, subprocess, file mutation or remote dispatch."""
import csv,io,itertools,time
from wjnrelay import require,exact,safe_name,notices,parse,Path,argparse,sys,json,re

def book(n):
    require(type(n) is int and n in (1,2),"one or two sheets required")
    return dict(zip("ABCDEFGHIJKLMNOP",itertools.product("12",repeat=2*n)))

def decode(sheets,letter):
    require(type(sheets) is list and type(letter) is str and letter in book(len(sheets)),"unknown selection, hold for review")
    choices=[]
    for sheet in sheets:
        require(type(sheet) is list and len(sheet)==2,"two pairs per sheet")
        for pair in sheet:
            require(type(pair) is list and len(pair)==2 and pair[0]!=pair[1],"bad alternatives")
            choices.append([safe_name(v) for v in pair])
    values=[p[int(k)-1] for p,k in zip(choices,book(len(sheets))[letter])]
    return values,"The reviewer selected "+", ".join(values[:-1])+" and "+values[-1]+" in order."

def table(raw):
    rows=list(csv.reader(io.StringIO(raw),strict=True))
    require(len(rows)>1 and rows[0]==["item","units"],"expected item,units")
    out={}
    for row in rows[1:]:
        require(len(row)==2 and row[0] not in out and re.fullmatch("[0-9]{1,8}",row[1]),"invalid table")
        out[safe_name(row[0])]=int(row[1])
    return out

def check(before,after,limit):
    a,b=table(before),table(after)
    require(list(a)==list(b) and type(limit) is int and limit>=0,"inconsistent table or limit")
    changes=[dict(row=k,item=x,old=a[x],new=b[x]) for k,x in enumerate(a,2) if a[x]!=b[x]]
    require(changes,"no change")
    total=sum(b.values())
    return dict(changes=changes,total=total,count=len(b),exit=int(total>limit))

def inspect_files(old,new,limit):
    start=time.perf_counter_ns()
    result=check(old.read_text(encoding="utf8"),new.read_text(encoding="utf8"),limit)
    return dict(result,file=new.name,limit=limit,us=(time.perf_counter_ns()-start+999)//1000)

def report(r):
    exact(r,"file limit changes total count exit us")
    require(type(r["file"]) is str and re.fullmatch("[a-zA-Z0-9_-]+[.]csv",r["file"]),"unsafe label")
    for key in "total count us exit limit".split():
        require(type(r[key]) is int and r[key]>=0,"invalid measurement")
    require(r["exit"]==int(r["total"]>r["limit"]) and r["count"]>0,"contradictory check")
    require(type(r["changes"]) is list and r["changes"],"missing changes")
    text=[]
    seen=set()
    for c in r["changes"]:
        exact(c,"row item old new")
        safe_name(c["item"])
        require(all(type(c[k]) is int and c[k]>=0 for k in ("row","old","new")) and
                2<=c["row"]<=r["count"]+1 and c["row"] not in seen and c["old"]!=c["new"],"invalid change")
        text.append("Row {row} ({item}) moved from {old} to {new} units.".format(**c))
        seen.add(c["row"])
    return ("In {file} the capacity test checked {count} entries in {us} microseconds. "
            "The total was {total} against a limit of {limit}. The exit code was {exit}. ".format(**r)+" ".join(text))

def schedule(events,delay=5,separate=False,closed=True):
    """Input is an ordered event stream. Each yield is due before reading later events."""
    require(type(delay) is int and delay>=0,"bad delay")
    pending=[];last=-1;deadline=None
    for i,e in enumerate(events):
        exact(e,"at stats notices pairs")
        t=e["at"]
        require(type(t) is int and t>=last,"time went backwards")
        report(e["stats"])
        decode([e["pairs"]],"A")
        literal=notices(e["notices"])
        if e["stats"]["exit"]:literal="Warning. The capacity check failed.\n"+literal
        if pending and deadline<t:
            yield "review",deadline,pending,""
            pending=[]
        if literal:
            yield "hold",t,[i],literal
        if not pending:deadline=t+delay
        pending=pending+[i]
        if separate or literal or deadline<=t or len(pending)==2:
            yield "review",t,pending,""
            pending=[]
        last=t
    if pending:yield "review",last if closed else deadline,pending,""

def receipt(events,codes,delay=5,separate=False,closed=True):
    require(type(events) is list and events and type(codes) is list,"missing events or responses")
    sections=[];holds=[];at=0;missing=False
    for kind,t,idx,literal in schedule(events,delay,separate,closed):
        if kind=="hold":
            holds.append(literal)
            sections.append(f"At tick {t} wake the operator immediately and hold the work.\n"+literal.rstrip())
        else:
            code=codes[at] if at<len(codes) else None
            at+=1
            if code is None:
                missing=True
                line="The private review is missing. Ask the reviewer before closing this work."
            else:
                _,line=decode([events[i]["pairs"] for i in idx],code)
            sections.append(f"At tick {t} review "+", ".join(str(i+1) for i in idx)+". "+line+"\n"+
                            "\n".join(report(events[i]["stats"]) for i in idx))
    require(len(codes)<=at,"extra replies")
    nextstep=("Hold the work for the operator." if holds else
              "Wait for the reviewer." if missing else "File the local review.")
    if missing:nextstep+=" The private review is missing."
    return dict(next=nextstep,alerts=holds,sections=sections)

def cli(args):
    p=argparse.ArgumentParser(prog="wjnscript bundle")
    p.add_argument("manifest",type=Path)
    p.add_argument("--log",type=Path)
    p.add_argument("--section",type=int)
    o=p.parse_args(args)
    try:
        x=parse(o.manifest.read_text(encoding="utf8"))
        if o.section is None:
            exact(x,"events codes")
            require(o.log is not None,"specify --log for a new record")
            r=receipt(**x)
            with o.log.open("x",encoding="utf8",newline="\n") as f:json.dump(r,f,ensure_ascii=False,indent=2)
            print(r["next"],"".join(r["alerts"]),f'Read sections 1 through {len(r["sections"])} with bundle {o.log} --section NUMBER.')
        else:
            exact(x,"next alerts sections")
            require(o.log is None and 1<=o.section<=len(x["sections"]),"unknown section")
            print(x["next"],"".join(x["alerts"]),x["sections"][o.section-1],sep="\n")
        return 0
    except (OSError,ValueError,KeyError,TypeError,IndexError,csv.Error) as e:
        print("Refused. Hold the work.",e,file=sys.stderr)
        return 1

def capacity(args):
    p=argparse.ArgumentParser(prog="wjnscript capacity")
    p.add_argument("before",type=Path)
    p.add_argument("after",type=Path)
    p.add_argument("limit",type=int)
    o=p.parse_args(args)
    try:
        result=inspect_files(o.before,o.after,o.limit)
        report(result)
        print(json.dumps(result))
        return result["exit"]
    except (OSError,ValueError,csv.Error) as exc:
        print("Refused. Hold the work.",exc,file=sys.stderr)
        return 2
if __name__=="__main__":sys.exit(capacity(sys.argv[1:]))
