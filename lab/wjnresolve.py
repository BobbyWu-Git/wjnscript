"""Optional second knowledge setting. Only explicitly settled local forms qualify."""
from wjnrelay import *
SIGNED=re.compile(r"([123])\. ([A-Za-z][A-Za-z0-9_-]{0,40})\. First ([A-Za-z][A-Za-z0-9_-]{0,40}), second ([A-Za-z][A-Za-z0-9_-]{0,40})\. The signed review supersedes ([A-Za-z][A-Za-z0-9_-]{0,40}) and selects ([A-Za-z][A-Za-z0-9_-]{0,40})\.")
def source_code(text,pairs,fields):
    rows=text.split("\n")
    require(len(rows)==len(pairs)==len(fields)==3,"incomplete review")
    flags=[]
    for i,(line,pair,field) in enumerate(zip(rows,pairs,fields),1):
        m=SIGNED.fullmatch(line)
        require(bool(m),"unrecognized disposition. Escalate in full.")
        number,label,left,right,old,current=m.groups()
        require(number==str(i) and label==field and [left,right]==pair and left!=right and
                {old,current}=={left,right},"review mismatch")
        flags.append(pair.index(current))
    return symbol(flags)
def local_file(code,table):
    require(type(table) is list and len(table)==3,"missing private sheet")
    for pair in table:
        require(type(pair) is list and len(pair)==2 and all(type(v) is str and re.fullmatch("[A-Z]",v) for v in pair)
                and pair[0]!=pair[1],"invalid bin pair")
    return "".join(pair[x] for pair,x in zip(table,bits(code)))
def resolve(packet):
    exact(packet,"order signed fields bins")
    order=packet["order"]
    require(order["kind"]=="review" and order["code"] is None,"a blank review order is required")
    code=source_code(packet["signed"],order["choices"],packet["fields"])
    row=relay(dict(order,code=code))
    document=local_file(code,packet["bins"])
    alert=notices(order["notices"])
    return dict(full=row["full"]+"\nThe local work bins are "+", ".join(document)+".",
                artifact=document,notice=alert,route="hold" if alert else "local")
def observe(old,new,result):
    exact(result,"test exit count elapsed_ms")
    a=old.read_bytes().splitlines(keepends=True)
    b=new.read_bytes().splitlines(keepends=True)
    at=next((i for i,(x,y) in enumerate(zip(a,b),1) if x!=y),min(len(a),len(b))+1)
    require(a!=b,"no file change")
    state=dict(result,file=new.name,line=at)
    collect(state)
    return state
def cli(args):
    ap=argparse.ArgumentParser(prog="wjnscript")
    sub=ap.add_subparsers(dest="command",required=True)
    r=sub.add_parser("resolve")
    r.add_argument("file",type=Path)
    r.add_argument("--log",type=Path,required=True)
    q=sub.add_parser("observe")
    for x in ("old","new","result"):q.add_argument(x,type=Path)
    o=ap.parse_args(args)
    try:
        if o.command=="resolve":
            record=resolve(parse(o.file.read_text(encoding="utf8")))
            with o.log.open("x",encoding="utf8",newline="\n") as f:json.dump(record,f,indent=2,ensure_ascii=False)
        else:record=observe(o.old,o.new,parse(o.result.read_text(encoding="utf8")))
        print(json.dumps(record,ensure_ascii=False))
    except (KeyError,TypeError,IndexError,OSError,ValueError) as exc:
        print("Refused:",exc,file=sys.stderr)
        return 1
    return 0
