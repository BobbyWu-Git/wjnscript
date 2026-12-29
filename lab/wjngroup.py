"""Seven-sheet local receiver. No inference, shell commands or external effects."""
from wjnbundle import report,decode
from wjnrelay import argparse,exact,json,notices,parse,Path,require,sys
from wjnplan import schedule_stream
from itertools import groupby
import re

def batches(events):
    require(type(events) is list and events,"no events")
    wake=[];sheet=0;origin=-1
    # At most five empty ticks are needed between arrivals. Keep original timestamps.
    stamps=[]
    for tick,stream in groupby(events,lambda x:x["at"]):
        require(type(tick) is int and tick>origin,"invalid or unordered tick")
        for t in range(origin+1,min(tick,origin+6)):
            stamps.append(t);wake.append((0,""))
        origin=tick
        rows=list(stream);text=""
        for e in rows:
            exact(e,"at stats notices pairs")
            report(e["stats"])
            decode([e["pairs"]],"A")
            if e["stats"]["exit"]:text+="Warning. The capacity check failed.\n"
            text+=notices(e["notices"])
        stamps.append(tick);wake.append((len(rows),text))
    for ix,kind,n in schedule_stream([(size,bool(s),False) for size,s in wake]):
        if kind=="hold":yield stamps[ix],[],wake[ix][1]
        else:
            yield stamps[ix],list(range(sheet,sheet+n)),""
            sheet+=n

def receive(doc,maps):
    exact(doc,"events codes")
    events,codes=doc["events"],doc["codes"]
    require(type(events) is list and type(maps) is list and len(events)==len(maps),"one map per sheet required")
    require(type(codes) is list,"codes must be a list")
    sections=[];holds=[];result="";i=0;missing=False
    for tick,indices,literal in batches(events):
        if literal:
            holds.append(literal)
            sections.append(f"At tick {tick} hold this revision immediately.\n"+literal.rstrip())
            continue
        code=codes[i] if i<len(codes) else None
        i+=1
        if code is not None:
            require(type(code) is str and len(code)==len(indices) and re.fullmatch("[ABCD]+",code),"invalid review code")
        selected=[];filed="";notes=[]
        for j,k in enumerate(indices):
            e=events[k];m=maps[k]
            exact(m,"pairs bins")
            require(m["pairs"]==e["pairs"],"stale or reordered alternatives")
            bins=m["bins"]
            require(type(bins) is list and len(bins)==2,"wrong map length")
            for p in bins:
                require(type(p) is list and len(p)==2 and p[0]!=p[1] and
                        all(type(v) is str and re.fullmatch("[A-Z]",v) for v in p),"invalid bins")
            if code is not None:
                selected.extend(decode([e["pairs"]],code[j])[0])
                filed+="".join(decode([bins],code[j])[0])
            notes.append(report(e["stats"]))
        if code is None:
            missing=True
            text="The private review is missing. Wait for the reviewer."
        else:
            text="The reviewer selected "+", ".join(selected)+". The local filing bins are "+filed+"."
            result+=filed
        sections.append(f"At tick {tick} review sheets {indices[0]+1} through {indices[-1]+1}. "+text+"\n"+"\n".join(notes))
    require(i>=len(codes),"extra responses")
    step="Hold the work for the operator." if holds else "Wait for the reviewer." if missing else "File the local review."
    if missing:step+=" The private review is missing."
    else:sections.append("The local filing bins in order are "+", ".join(result)+".")
    return dict(log=dict(next=step,alerts=holds,sections=sections),filing=None if missing else result)
def cli(args):
    ap=argparse.ArgumentParser(prog="wjnscript batch")
    ap.add_argument("manifest",type=Path)
    ap.add_argument("sheet",type=Path)
    ap.add_argument("--log",type=Path,required=True)
    o=ap.parse_args(args)
    try:
        outcome=receive(*(parse(p.read_text(encoding="utf8")) for p in [o.manifest,o.sheet]))
        log=outcome["log"]
        with o.log.open("x",encoding="utf8",newline="\n") as f:json.dump(log,f,ensure_ascii=False,indent=2)
        print(log["next"],"".join(log["alerts"]),sep="\n")
        if outcome["filing"] is not None:print(log["sections"][-1])
        print(f"Read the complete local record with bundle {o.log} --section NUMBER (1 to {len(log['sections'])}).")
        return 1 if log["alerts"] or outcome["filing"] is None else 0
    except (OSError,KeyError,TypeError,ValueError,IndexError) as exc:
        print("Refused. Hold the work.",exc,file=sys.stderr)
        return 2
