"""Optional receiver endpoint. Keep the local filing sheet on the receiver machine."""
from wjnbundle import receipt,schedule,decode
from wjnrelay import parse,require,exact,Path,argparse,json,sys,re

def file_locally(manifest,sheet):
    exact(manifest,"events codes")
    events,codes=manifest["events"],manifest["codes"]
    log=receipt(events,codes)
    require(type(sheet) is list and len(sheet)==len(events),"one private map per sheet required")
    for item,event in zip(sheet,events):
        exact(item,"pairs bins")
        require(item["pairs"]==event["pairs"],"stale or reordered alternatives")
        bins=item["bins"]
        require(type(bins) is list and len(bins)==2,"wrong map length")
        for pair in bins:
            require(type(pair) is list and len(pair)==2 and all(type(x) is str and re.fullmatch("[A-Z]",x) for x in pair)
                    and pair[0]!=pair[1],"two distinct uppercase bins required")
    windows=[idx for kind,t,idx,literal in schedule(events) if kind=="review"]
    if len(codes)<len(windows) or None in codes:return dict(log=log,filing=None)
    result=[]
    for idx,c in zip(windows,codes):
        entries,_=decode([sheet[k]["bins"] for k in idx],c)
        result.extend(entries)
    log["sections"].append("The local filing bins in order are "+", ".join(result)+".")
    return dict(log=log,filing="".join(result))

def cli(args):
    ap=argparse.ArgumentParser(prog="wjnscript file")
    ap.add_argument("manifest",type=Path)
    ap.add_argument("sheet",type=Path)
    ap.add_argument("--log",type=Path,required=True)
    o=ap.parse_args(args)
    try:
        outcome=file_locally(*(parse(p.read_text(encoding="utf8")) for p in [o.manifest,o.sheet]))
        log=outcome["log"]
        with o.log.open("x",encoding="utf8",newline="\n") as f:json.dump(log,f,ensure_ascii=False,indent=2)
        print(log["next"],"".join(log["alerts"]),sep="\n")
        if outcome["filing"] is not None:print(log["sections"][-1])
        print(f"Read the complete local record with bundle {o.log} --section NUMBER (1 to {len(log['sections'])}).")
        return 1 if log["alerts"] or outcome["filing"] is None else 0
    except (OSError,KeyError,TypeError,ValueError,IndexError) as exc:
        print("Refused. Hold the work.",exc,file=sys.stderr)
        return 2
