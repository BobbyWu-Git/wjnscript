"""WJNscript context storage and projection. Standard library, no model calls."""
import collections,datetime,hashlib,itertools,json,os,re,sys,time,zlib
from pathlib import Path

MAGIC=b"WJNF\x01"
PATH=re.compile(r"(?:[A-Za-z]:[\\/]|/)(?:[A-Za-z0-9_.-]+[\\/]){2,}")
STAMP=re.compile(r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)( .{0,120}?\b(?:event|id)=)(\d+)(.*)$",re.S)
HEADER=re.compile(r"^\$ [^\r\n]{1,500}$")
def dump(x):return json.dumps(x,separators=(",",":"),ensure_ascii=True).encode()
def body_sha(raw):return hashlib.sha256(raw).hexdigest()
def parse(text):
    lines=text.splitlines(keepends=True)
    boundaries=[0]+[j for j,x in enumerate(lines) if j and HEADER.fullmatch(x.rstrip("\r\n"))]
    boundaries.append(len(lines))
    for a,b in zip(boundaries,boundaries[1:]):
        if a==b:continue
        group=lines[a:b]
        title=group[0].rstrip("\r\n")
        if not HEADER.fullmatch(title):
            # Plain files get bounded addressable pages.
            for start in range(0,len(group),128):
                yield "",a+start,group[start:start+128]
        else:yield title,a,group

def common(a,b):
    n=min(len(a),len(b));left=0
    while left<n and a[left]==b[left]:left+=1
    right=0
    while right<n-left and a[-1-right]==b[-1-right]:right+=1
    return left,right
def runlength(seq):
    for key,g in itertools.groupby(seq):yield key,sum(1 for _ in g)
def pack_runs(seq):
    return [v if n==1 else [v,n] for v,n in runlength(seq)]
def table(s):
    if not s.lstrip().startswith("["):return None
    try:rows=json.loads(s)
    except (ValueError,RecursionError):return None
    if not isinstance(rows,list) or not rows or not isinstance(rows[0],dict):return None
    cols=list(rows[0])
    if not cols or any(not isinstance(x,dict) or list(x)!=cols for x in rows):return None
    return cols,rows
def unpack_table(t):
    _,header,values,indent,ending=t
    return (json.dumps([dict(zip(header,row)) for row in values],indent=indent)+ending).splitlines(True)
def storage(raw):
    text=raw.decode("utf8","surrogateescape")
    paths={};atoms={};items=[];last={};blocks=[];stats=collections.Counter()
    def intern(line):
        prev=atoms.get(line)
        if prev is not None:return prev
        idx=len(items);atoms[line]=idx
        def path(m):return "~"+str(paths.setdefault(m[0],len(paths)))+"~"
        value=PATH.sub(path,line.replace("~","~~"))
        items.append(value)
        return idx
    for title,offset,lines in parse(text):
        stats["lines"]+=len(lines)
        # A column set is used only if its exact original serialization is recoverable.
        trim=next((j for j in range(len(lines)-1,0,-1) if lines[j].rstrip("\r\n").endswith("]") and not lines[j].startswith("[exit ")),None) if len(lines)>1 and lines[1].lstrip().startswith("[") else None
        if trim and title:
            source="".join(lines[1:trim+1]);tab=table(source)
            if tab:
                cols,rows=tab
                ending=source[len(source.rstrip("\r\n")):]
                for indent in (2,None,4):
                    candidate=["table",cols,[list(row.values()) for row in rows],indent,ending]
                    if unpack_table(candidate)==lines[1:trim+1]:
                        blocks.append(["t",intern(lines[0]),candidate,[intern(x) for x in lines[trim+1:]]])
                        stats["tables"]+=1;break
                else:candidate=None
                if candidate:continue
        # File changes are sequences of unique line references, relative to the previous read.
        if title and title.startswith(("$ cat ","$ type ","$ head ","$ read ","$ find ")):
            ids=[intern(x) for x in lines]
            if title in last:
                ref,old=last[title];l,r=common(old,ids)
                blocks.append(["d",ref,l,r,pack_runs(ids[l:len(ids)-r])]);stats["diffs"]+=1
            else:blocks.append(["f",pack_runs(ids)])
            last[title]=(len(blocks)-1,ids)
            continue
        seq=[];clock=number=0
        for line in lines:
            m=STAMP.fullmatch(line)
            if m and len(m[3])<=16 and str(int(m[3]))==m[3]:
                try:
                    instant=datetime.datetime.strptime(m[1],"%Y-%m-%dT%H:%M:%SZ")
                    current=int((instant-datetime.datetime(1970,1,1)).total_seconds())
                    if instant.isoformat()+"Z"!=m[1]:raise ValueError("noncanonical date")
                    value=int(m[3])
                    seq.append([current-clock,intern(m[2]),value-number,intern(m[4])])
                    stats["delta_events"]+=1
                    clock,number=current,value
                    continue
                except ValueError:pass
            seq.append(intern(line))
        blocks.append(["r",pack_runs(seq)])
    stats.update(paths=len(paths),unique_atoms=len(items),blocks=len(blocks))
    return [list(paths),items,blocks,stats]

def fold(raw):
    packed=storage(raw)
    return MAGIC+hashlib.sha256(raw).digest()+zlib.compress(dump(packed),6)
def unpack_runs(seq):
    for entry in seq:
        if type(entry) is int or len(entry)==4:yield entry
        else:
            v,n=entry
            if type(n)!=int or not 1<=n<=100_000_000:raise ValueError("invalid run")
            yield from itertools.repeat(v,n)
def unfold(payload):
    if not payload.startswith(MAGIC):raise ValueError("not a WJNscript context store")
    expected=payload[5:37]
    content=zlib.decompressobj()
    decoded=content.decompress(payload[37:])
    if content.unused_data or not content.eof:raise ValueError("truncated or trailing store")
    paths,items,blocks,stats=json.loads(decoded)
    def expand(m):return paths[int(m[1])] if m[1] else "~"
    items=[re.sub(r"~(\d*)~",expand,x) for x in items]
    out=[];files={}
    for j,b in enumerate(blocks):
        tag=b[0]
        if tag=="t":
            out.append(items[b[1]]);out.extend(unpack_table(b[2]));out.extend(items[x] for x in b[3])
        elif tag=="r":
            clock=number=0
            for x in unpack_runs(b[1]):
                if type(x) is int:out.append(items[x])
                else:
                    dt,p,dn,s=x;clock+=dt;number+=dn
                    out.append((datetime.datetime(1970,1,1)+datetime.timedelta(seconds=clock)).isoformat()+"Z"+items[p]+str(number)+items[s])
        elif tag in ("f","d"):
            if tag=="f":ids=list(unpack_runs(b[1]))
            else:
                _,ref,l,r,middle=b;old=files[ref]
                ids=old[:l]+list(unpack_runs(middle))+old[len(old)-r:]
            files[j]=ids
            out.extend(items[x] for x in ids)
        else:raise ValueError("unknown record")
    raw="".join(out).encode("utf8","surrogateescape")
    if hashlib.sha256(raw).digest()!=expected:raise ValueError("content check failed")
    return raw

SIGNAL=re.compile(r"\b(?:FAILED|ERROR|WARN(?:ING)?|Exception|Error|pending|blocked|denied|must|never|prohibited|requires?|invalidates?|override|retain|only|before|signed|unless)\b",re.I)
MODES=("edges","errors","outline","diff","tables","timeline","hybrid","indexed")
def clean(s,n=240):
    s=s.replace("\r","").strip("\n")
    return s if len(s)<=n else s[:n-1]+"…"
def classify(title,lines):
    if not title:return "prose"
    if len(lines)>1 and lines[1].strip()=="[":return "json"
    if any("PASSED [" in x for x in lines[:10]):return "tests"
    if any(STAMP.fullmatch(x) for x in lines[:5]):return "events"
    if any("def " in x or x.startswith(("class ","import ","from ")) for x in lines[:35]):return "code"
    if "find " in title or "tree " in title:return "paths"
    if "cat " in title and title.endswith(".toml"):return "config"
    if len(lines)>50:return "records"
    return "notes"
def blocks(text):
    for i,(cmd,at,ls) in enumerate(parse(text),1):
        yield i,cmd,at,ls,classify(cmd,ls)
def lines_of_body(cmd,ls):
    start=int(bool(cmd));stop=len(ls)
    while stop>start and not ls[stop-1].strip():stop-=1
    if stop>start and re.fullmatch(r"\[exit \d+\]",ls[stop-1].strip()):stop-=1
    return ls[start:stop]
def preview(raw,mode="outline",limit=12000):
    if mode not in MODES:raise ValueError("unknown view")
    text=raw.decode("utf8","replace")
    docs=list(blocks(text))
    out=["Folded evidence. Fetch by @block or find a literal in the local store. Ranges are 1-based. × counts repeated lines."]
    seen={};paths={};emitted=set()
    def shortpath(m):
        p=m[0]
        if len(p)<26:return p
        return "$p"+str(paths.setdefault(p,len(paths)))
    for j,cmd,at,ls,kind in docs:
        body=lines_of_body(cmd,ls)
        head=f"@{j} {clean(cmd or 'text',95)} [{len(body)}]"
        if mode in ("outline","indexed"):head=f"@{j} {clean(cmd[2:] or 'text',85)}"
        if cmd and cmd in seen and mode not in ("edges","errors"):
            k,prev=seen[cmd];seen[cmd]=(j,body)
            if prev==body:
                out.append(f"{head} =@{k}");continue
            a,z=common(prev,body)
            changed=body[a:len(body)-z]
            head+=f" Δ@{k} L{a+1} -{len(prev)-a-z} +{len(changed)}"
            body=changed
        elif cmd:seen[cmd]=(j,body)
        content="".join(body)
        summary=[]
        if kind=="prose" and j==1 or j==len(docs):
            summary=[clean(content,1250)]
        elif not cmd:
            if mode!="outline":summary=[clean(content,140)]
        elif len(body)<=25 and len(content)<1050 and (mode!="outline" or SIGNAL.search(content)):
            summary=[clean(x,280)+(f" ×{n}" if n>1 else "") for x,n in runlength(body)]
        elif kind=="json" and (tab:=table(content)) is not None:
            cols,rows=tab
            summary=[f"{len(rows)} rows "+",".join(cols)]
            if mode in ("tables","hybrid","errors","diff"):
                chosen=[x for x in rows if "expected" in x and "observed" in x and x["expected"]!=x["observed"]]
                for row in (chosen or rows)[:3]:
                    summary.append(clean(" ".join(str(row[k]) for k in cols),180))
        elif kind=="code" and mode!="edges":
            symbols=re.findall(r"(?m)^(?:class|def) ([a-zA-Z0-9_]+)",content)
            if symbols:summary.append("exports "+",".join(symbols[:3 if mode in ("indexed","outline") else 10]))
        elif kind=="config":
            summary=[clean(x) for x in body if " = " in x][:5]
        elif kind=="events" and mode in ("timeline","hybrid","tables"):
            events=[STAMP.fullmatch(s) for s in body];events=[e for e in events if e]
            if events:
                start=events[0];summary.append(f"{start[1]} id={start[3]}")
                for m in [e for e in events if SIGNAL.search(e[4]) or "resume" in e[4]][:5]:
                    t=datetime.datetime.fromisoformat(m[1][:19])-datetime.datetime.fromisoformat(start[1][:19])
                    summary.append(clean(f"+{int(t.total_seconds())}s id+{int(m[3])-int(start[3])} {m[4]}"))
        else:
            if mode in ("edges","diff","tables","hybrid","timeline"):
                summary.extend(clean(a,115) for a in body[:2]+body[-2:])
            if mode!="edges":
                marked=[s for s in body if SIGNAL.search(s) and not s.strip().startswith(("def ","#"))]
                summary.extend(clean(x,180) for x in marked[:(3 if mode in ("indexed","outline") else 7)])
            if kind=="tests":summary.extend(clean(s) for s in body[-1:])
        current=[]
        for s in summary:
            if not s:continue
            if mode!="edges" and (cmd,s) in emitted:continue
            emitted.add((cmd,s))
            current.append(PATH.sub(shortpath,s))
        out.append(head+("\n"+"\n".join(current) if current else ""))
    intro=["$p"+str(i)+"="+p for p,i in paths.items()]
    result="\n".join(intro+out)
    if len(result)>limit:
        result=result[:limit//2]+"\n… middle folded, use find …\n"+result[-limit//2:]
    return result

def fetch(raw,selector):
    text=raw.decode("utf8","replace")
    if not re.fullmatch(r"@\d+(?::\d+(?:-\d+)?)?",selector):raise ValueError("use @block or @block:start-end")
    address,_,span=selector[1:].partition(":")
    for j,cmd,at,ls,kind in blocks(text):
        if j!=int(address):continue
        if not span:return "".join(ls)
        start,_,stop=span.partition("-")
        a=int(start);b=int(stop or start)
        if not 1<=a<=b<=len(ls):raise ValueError("invalid line range")
        return "".join(ls[a-1:b])
    raise ValueError("unknown block")

def search(raw,terms,per_term=6):
    """Literal-only retrieval from the original. Include whole JSON records on field matches."""
    text=raw.decode("utf8","replace")
    terms=list(dict.fromkeys(x for x in terms if x))
    remaining=dict.fromkeys(terms,per_term);results=[]
    for j,cmd,at,ls,kind in blocks(text):
        relevant=[term for term in terms if remaining[term] and term in "".join(ls)]
        if not relevant:continue
        if kind=="json" and (tab:=table("".join(lines_of_body(cmd,ls)))) is not None:
            for k,row in enumerate(tab[1],1):
                line=json.dumps(row,ensure_ascii=False,separators=(",",":"))
                hit=[x for x in relevant if remaining[x] and x in line]
                if hit:
                    results.append(f"@{j} row {k} "+line)
                    for x in hit:remaining[x]-=1
            continue
        offset=0
        for line,n in runlength(ls):
            offset+=n
            hit=[x for x in relevant if remaining[x] and x in line]
            if hit:
                results.append(f"@{j}:{offset-n+1} "+clean(line,350)+(f" ×{n}" if n>1 else ""))
                for x in hit:remaining[x]-=1
    return "\n".join(results)

def save(path,data):
    with Path(path).open("xb") as f:f.write(data)
def cli(argv):
    import argparse
    p=argparse.ArgumentParser(prog="wjnscript")
    p.add_argument("action",choices=["fold","unfold","view","fetch","find"])
    p.add_argument("file",type=Path)
    p.add_argument("terms",nargs="*")
    p.add_argument("-o","--output",type=Path)
    args=p.parse_args(argv)
    try:
        data=args.file.read_bytes()
        if args.action=="fold":
            target=args.output or Path(str(args.file)+".wjn")
            blob=fold(data)
            if unfold(blob)!=data:raise ValueError("byte comparison failed")
            save(target,blob)
            print("Store:",target,file=sys.stderr)
            out=preview(data).encode()+b"\n"
        else:
            raw=unfold(data)
            if args.action=="unfold":out=raw
            elif args.action=="view":out=preview(raw).encode()+b"\n"
            elif args.action=="fetch" and len(args.terms)==1:out=fetch(raw,args.terms[0]).encode()
            elif args.action=="find" and args.terms:out=search(raw,args.terms).encode()+b"\n"
            else:raise ValueError("missing or invalid arguments")
            if args.output:
                save(args.output,out);return 0
        sys.stdout.buffer.write(out);return 0
    except (ValueError,TypeError,AttributeError,IndexError,KeyError,OverflowError,OSError,zlib.error,RecursionError) as e:
        print("error:",e,file=sys.stderr);return 1
