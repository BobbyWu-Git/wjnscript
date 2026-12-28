"""Render saved protocol messages and strictly validate their outer record shape."""
import argparse
from pathlib import Path
from wjnrelay import parse,transcript,exact,require
import sys

def local(row):
    exact(row,"full artifact notice route")
    require(row["route"] in ("hold","local"),"unexpected local route")
    require(type(row["artifact"]) is str and len(row["artifact"])==3 and row["artifact"].isalpha()
            and row["artifact"].isupper() and row["artifact"].isascii(),"bad local assignment")
    require(type(row["full"]) is str and row["full"].endswith("The local work bins are "+", ".join(row["artifact"])+"."),
            "local artifact does not match")
    require(type(row["notice"]) is str and row["notice"] in row["full"] and
            bool(row["notice"])==(row["route"]=="hold"),"notice does not match")
    return row["full"]
def sentences(obj):
    if type(obj) is dict and obj.get("status")=="refused":
        exact(obj,"status notices")
        from wjnrelay import notices
        return "The message was refused. Keep work on hold and inspect the original input.\n"+notices(obj["notices"])
    if type(obj) is dict and "artifact" in obj:return local(obj)
    failure=None
    if type(obj) is dict:
        exact(obj,"rows error")
        failure=obj["error"]
        require(failure in (None,"Refused an invalid review token. The local work is on hold."),"unknown rejection")
        obj=obj["rows"]
    require(type(obj) is list and obj,"empty or unknown log")
    if len(obj)==4 and "artifact" in obj[1]:
        from wjnrelay import relay
        for j in (0,3):require(relay(obj[j]["packet"])==obj[j],"inconsistent check")
        return "\n".join([obj[0]["full"],local(obj[1]),local(obj[2]),obj[3]["full"]])
    rows=transcript([r["packet"] for r in obj])
    require(rows==obj,"inconsistent relay log")
    return "\n".join([r["full"] for r in rows]+([failure] if failure else []))
def cli(args):
    ap=argparse.ArgumentParser(prog="wjnscript explain")
    ap.add_argument("file",type=Path)
    try:
        text=sentences(parse(ap.parse_args(args).file.read_text(encoding="utf8")))
        sys.stdout.buffer.write((text+"\n").encode())
    except (OSError,ValueError,KeyError,IndexError,TypeError) as exc:
        print("Refused:",exc,file=sys.stderr)
        return 1
    return 0

def submit(args):
    """A refused input cannot produce actions. Preserve any valid literal alerts."""
    from wjnrelay import notices
    import json
    ap=argparse.ArgumentParser(prog="wjnscript relay")
    ap.add_argument("file",type=Path)
    ap.add_argument("--log",required=True,type=Path)
    a=ap.parse_args(args)
    found=[]
    try:
        data=parse(a.file.read_text(encoding="utf8"))
        for item in data if type(data) is list else []:
            if type(item) is not dict or type(item.get("notices")) is not list:continue
            for n in item["notices"]:
                try:notices([n])
                except (TypeError,ValueError,KeyError):continue
                found.append(n)
        rows=transcript(data)
    except (ValueError,KeyError,IndexError,TypeError,OSError) as error:
        refusal=dict(status="refused",notices=found)
        print(sentences(refusal),file=sys.stderr)
        try:
            with a.log.open("x",encoding="utf8") as f:json.dump(refusal,f,indent=2,ensure_ascii=False)
        except OSError as exc:print("Could not save refusal:",exc,file=sys.stderr)
        print("Refused:",error,file=sys.stderr)
        return 1
    try:
        with a.log.open("x",encoding="utf8",newline="\n") as f:json.dump(rows,f,indent=2,ensure_ascii=False)
        print(json.dumps([dict(id=r["packet"]["id"],route=r["route"],deliver=r["deliver"]) for r in rows],ensure_ascii=False))
    except OSError as exc:
        print("Refused:",exc,file=sys.stderr)
        return 1
    return 0
