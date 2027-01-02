"""Read a free-message journal. The sender-side record and recipient's interpretation are separate."""
from wjnrelay import parse,require,exact,Path,argparse,json,sys

def render(doc,form='source',number=None):
    exact(doc,"prior records")
    require(form in ('source','received','wire'),"unknown side")
    require(type(doc["prior"]) is str and type(doc["records"]) is list and doc['records'],"empty transcript")
    if number is not None:require(1<=number<=len(doc["records"]),"message outside page")
    lines=[doc["prior"]]
    for k,r in enumerate(doc['records'],1):
        exact(r,"source received notice wire right")
        require(all(type(r[x]) is str for x in ('source','received','wire','notice')) and type(r['right']) is bool,"invalid message")
        require(r['source'].strip() and r['wire'].strip(),"missing record")
        if r['notice']:require(r['notice'] in r['wire'],"literal notice is missing")
        if number is not None and k!=number:continue
        if form!='source' and not r["right"]:
            lines.append("This message did not pass the checks. Read the source before acting.")
        lines.append(f"{k}. "+(r[form] or "The receiving desk did not return a readable record."))
        if form=="received" and r["notice"] and r["notice"] not in r["received"]:
            lines.append("The original notice follows.")
            lines.append(r["notice"])
    return "\n".join(lines)

def cli(args):
    p=argparse.ArgumentParser(prog='wjnscript print')
    p.add_argument('log',type=Path)
    p.add_argument('--side',choices=['source','received','wire'],default='source')
    p.add_argument('--number',type=int)
    o=p.parse_args(args)
    try:
        print(render(parse(o.log.read_text(encoding='utf8')),o.side,o.number))
        return 0
    except (OSError,KeyError,IndexError,TypeError,ValueError) as e:
        print("Refused. Get the full sender record.",e,file=sys.stderr)
        return 1
