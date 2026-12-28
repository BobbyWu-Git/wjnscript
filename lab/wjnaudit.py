"""Build an audited reading view of an ordinary UTF-8 log. No inference or network."""
import argparse
from collections import Counter,defaultdict
from decimal import Decimal,InvalidOperation
from pathlib import Path
import re
import sys
from wjnfocus import COMMAND,PROTECT,words


# Prefer full dates and clock readings over their components. Alphabetic fragments
# of identifiers and numeric parts are probed independently.
TOKEN=re.compile(r"\d{4}[-/]\d{1,2}[-/]\d{1,2}(?:T\d\d:\d\d(?::\d\d)?)?|\d{1,2}:\d\d(?::\d\d)?|[-+]?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?|[^\W\d_]+")
STATES=set("yes no pass fail passed failed open closed pending blocked on off true false denied granted ok hold ready done accepted cancelled rejected live old active inactive waiting stopped draft signed unsigned missing unknown paused valid invalid".split())
GUARD=re.compile(r"\b(?:shall|proscribed|mustn['’]t|mayn['’]t|okayed|barred|dangerous|requires? (?:a )?signature|gated|strictly|unauthori[sz]ed|waiting for|alert|prohibition|permission)\b",re.I)
LIMIT=re.compile(r"(?i)(?:[<>=!]=|[<>≤≥]|\b(?:at (?:least|most)|ceiling|threshold|limit|floor|max(?:imum)?|(?<!\d )min(?:imum)?|above|below|under|over|cap|up to|less than|more than|exceed\w*|within|tolerance|boundary|prior|baseline|previous|earlier|before|was|from)\b)")
UNIT=re.compile(r"\s*(%|mm|cm|km|kg|ms|mb|gb|gu|kwh|ml|mph|psi|rpm|seconds?|meters?|minutes?|frames?|points?|degrees?|[sgmlh])(?=\W|$)",re.I)
BIND=re.compile(r"([^\W\d][\w.-]{0,42})\s*(?:[=:<>≤≥]+|(?:limit|threshold|was|is|at most|at least|previous|above|below|maximum|minimum)\s*[=:]?)\s*$",re.I)
ID=re.compile(r"(?i)\b(?:[a-z]+[-_./]?\d+[\w.-]*|\d+[a-z]+\w*)\b")
def kind(s):
    if s[0].isalpha():return "state" if s.lower() in STATES else "word"
    if ":" in s or s[:4].isdigit() and len(s)>4 and s[4] in "/-":return "time"
    return "number"
def key(k,v):
    if k=="number":
        try:return Decimal(v)
        except InvalidOperation:return Decimal(0)
    if k=="time":return tuple(int(s) if len(s)<10 else 0 for s in re.findall(r"\d+",v))
    return v.casefold()
def layout(s):
    # Keep ID prefixes, delimiters, sign words and number types distinct.
    return re.sub(r"\b[A-Za-z]\b","@",re.sub(r"\d+","#",s)).casefold()
def cost(s):
    return 1+sum(max(1,len(t)/4) if t[0].isalpha() else max(1,len(t)/3)
                 for t in re.findall(r"[^\W\d_]+|\d+|[^\s\w]|_",s))
def numeric(line,fields):
    for token in fields:
        if kind(token[0])!="number":continue
        left=line[max(0,token.start()-75):token.start()]
        unit=UNIT.match(line,token.end())
        bound=BIND.search(left)
        name=bound[1].casefold() if bound else ""
        if name in {"limit","max","maximum","min","minimum","threshold","was","before","baseline","prior","cap"}:name=""
        yield key("number",token[0]),name,unit[1].lower().rstrip("s") if unit and len(unit[1])>2 and unit[1].lower().endswith("s") else unit[1].lower() if unit else "",left
def required(lines,fields):
    protected=set()
    rules=defaultdict(list)
    observations=[]
    for i,line in enumerate(lines):
        hit=PROTECT.search(line) or GUARD.search(line)
        wrapped=i and i-1 in protected and line.strip() and (line[0].isspace() or lines[i-1].rstrip().endswith(":"))
        if hit or wrapped:protected.add(i)
        for v,name,unit,left in numeric(line,fields[i]):
            if (LIMIT.search(left[-22:]) and not re.search(r"(?i)\d\s+min\s*[^\d]*$",left)) or re.search(r"(?i)(?:cap|limit|threshold|baseline|previous|max|min)$",name):
                protected.add(i)
                name=re.sub(r"(?i)[_.-]?(?:cap|limit|threshold|baseline|previous|max|min)$","",name)
                rules[name,unit].append(v)
            observations.append((i,v,name,unit,left))
    # Match a named field across the file. With only a shared unit we can
    # detect nearby readings or a change of side within one measurement series.
    side={}
    for i,v,name,unit,left in observations:
        if name and ((name,unit) in rules or (name,"") in rules):
            protected.add(i)
        if unit:
            for threshold in set(rules.get(("",unit),())):
                near=abs(v-threshold)<=max(Decimal(".01"),abs(threshold)*Decimal(".05"))
                metric=tuple(re.findall(r"[a-z]+",left.lower())[-2:])
                subject=next(iter(ID.findall(lines[i])), "")
                tag=(unit,threshold,metric,subject or lines[i].split(" ",1)[0])
                if near:protected.add(i)
                if tag in side and i!=side[tag][1] and (side[tag][0]<threshold)!=(v<threshold):
                    protected.update((i,side[tag][1]))
                side[tag]=v,i
    # Explicit bare numeric limits (e.g. "limit 7") can be applied
    # unambiguously to adjacent single-column readings.
    for i,s in enumerate(lines):
        match=re.fullmatch(r"(?i)\s*(?:limit|cap|threshold|minimum|maximum)\s*[:=]?\s*([-+]?\d+(?:\.\d+)?)\s*",s)
        if not match:continue
        for j in range(i+1,len(lines)):
            if COMMAND.match(lines[j]):break
            if len(fields[j])==1 and kind(fields[j][0][0])=="number":protected.add(j)
    # Retain both ends of repeated keyed observations with a stable subject.
    seen={}
    for i,s in enumerate(lines):
        ids=ID.findall(s)
        if not ids:continue
        for name,v in re.findall(r"\b([a-zA-Z_]+)[:=]\s*([^\s,|]+)",s):
            tag=(ids[0],name.casefold())
            if tag in seen and seen[tag][0]!=v:
                protected.update((i,seen[tag][1]))
            seen[tag]=v,i
    return protected

def select(lines,fields,task):
    must=required(lines,fields)
    starts=sorted({0,len(lines)}|{i for i,s in enumerate(lines) if COMMAND.match(s)})
    terms=set(words(task))
    names=set(ID.findall(task))
    link_counts=Counter(x for l in lines for x in set(ID.findall(l)))
    sizes=list(map(cost,lines))
    candidates=[]
    keep=set(must)
    layouts=list(map(layout,lines))
    for a,b in zip(starts,starts[1:]):
        if b-a<=25:
            for j in range(a,b):names.update(x for x in ID.findall(lines[j]) if len(x)>=3 and x[0].isalpha())
    for a,b in zip(starts,starts[1:]):
        group=list(range(a,b))
        forms=Counter(layouts[j] for j in group if lines[j].strip())
        count=sum(forms.values())
        # Compare each recurring layout against the population of this output.
        # Leave anomalous cohorts intact even if they repeat many times together.
        common={x for x,n in forms.items() if n>=max(14,count*.085)}
        narrative=count>=15 and not common and sum(sizes[a:b])>850
        for j in group:
            line=lines[j]
            if j in must or j==a or not line.strip():
                if line.strip():keep.add(j)
                continue
            frequent=layout(line) in common
            if not frequent and not narrative:
                keep.add(j)
                continue
            if any(x in names and link_counts[x]<=20 for x in ID.findall(line)):
                keep.add(j)
                continue
            if narrative:
                overlap=terms.intersection(words(line))
                # Adjacent pieces of prose get one contiguous selection.
                rank=sum(min(len(w),10) for w in overlap)
                if rank or j==a+1:candidates.append((rank+1,[j]))
            elif j==a+1:
                candidates.append((1,[j]))
            elif fields[j] and any(kind(t[0])=="state" for t in fields[j]):
                # Rare state changes have priority over common transitions.
                if forms[layouts[j]]<=.12*count:candidates.append((2,[j]))
        # Identify changes of series even where both sides share a layout.
        # A short run of a different identifier prefix is evidence.
        for form in common:
            ids=[i for i in group if layouts[i]==form]
            lengths=Counter(tuple(len(t[0]) for t in fields[i] if kind(t[0])=="number")[:1] for i in ids)
            serial=[(i,int(m[0])) for i in ids if (m:=re.search(r"(?<!\d)\d{5,12}(?!\d)",lines[i]))]
            rises=sum(x[1]<y[1] for x,y in zip(serial,serial[1:]))
            if len(serial)>=10 and rises>=.80*len(serial):
                for (j,x),(k,y) in zip(serial,serial[1:]):
                    if x>=y:keep.update(range(max(a,j-2),min(b,k+3)))
            for i in ids:
                k=tuple(len(t[0]) for t in fields[i] if kind(t[0])=="number")[:1]
                if lengths[k]<len(ids)*.025:keep.add(i)
    # Soft budget. Reserve space for notices and avoid many isolated holes.
    budget=.17*sum(sizes)-sum(sizes[j] for j in keep)-70-40*sum(
        any(j not in keep for j in range(a,b)) for a,b in zip(starts,starts[1:]))
    for rank,chunk in sorted(candidates,key=lambda p:-p[0]):
        delta=sum(sizes[j] for j in chunk if j not in keep)+38
        if budget>=delta:
            keep.update(chunk)
            budget-=delta
    return keep,must

def escaped(s):
    return s if len(s)<=32 else s[:14]+"..."+s[-12:]
def notice(a,b,values,missing):
    parts=[]
    for k,vs in sorted(values.items()):
        lo,hi=(escaped(f(vs,key=lambda v:key(k,v))) for f in (min,max))
        parts.append(f"{k} {len(vs)} {lo}"+(".."+hi if hi!=lo else ""))
    return f"[gaps within L{a+1}-{b}, {missing} omitted: "+(", ".join(parts) or "spacing or symbols")+"]"

def render(text,task="",audit=None):
    lines=text.splitlines()
    fields=[list(TOKEN.finditer(line)) for line in lines]
    keep,must=select(lines,fields,task)
    # Include whitespace between adjacent retained entries.
    for j,line in enumerate(lines):
        if not line.strip() and (j==0 or j-1 in keep):keep.add(j)
    chunks=[]
    i=0
    while i<len(lines):
        show=i in keep
        j=i+1
        while j<len(lines) and (j in keep)==show:j+=1
        chunks.append((i,j,show))
        i=j
    output=[];stats=Counter()
    groups=defaultdict(lambda:defaultdict(list))
    group=0; grp=[]
    for j,s in enumerate(lines):
        if COMMAND.match(s):group=j
        grp.append(group)
    # A projection is a sequence of independent copy operations with
    # shared immutable spans. Replay the affected leaf after a one-field
    # edit. Equality of this leaf is equivalent to equality of the entire
    # pre-notice view with these copy operations held fixed.
    slots={j:pos for pos,j in enumerate(sorted(keep))}
    projected=[lines[j] for j in sorted(keep)]
    def replay(j):
        if j in slots:projected[slots[j]]=lines[j]
    for a,b,show in chunks:
        values=groups[grp[a]]
        if show:output.append(f"[L{a+1}-{b}]")
        for j in range(a,b):
            original=lines[j]
            if show:output.append(original)
            for t in fields[j]:
                v=t[0]; k=kind(v)
                # Incremental rebuild of the frozen projection. All other
                # fragments are shared. Keep each substitution local to RAM.
                replacement={"word":"Alt","state":"open","time":"2001-01-01","number":"0"}[k]
                if replacement==v:replacement={"word":"Other","state":"closed","time":"2002-01-01","number":"1"}[k]
                changed=original[:t.start()]+replacement+original[t.end():]
                pos=slots.get(j)
                previous=projected[pos] if pos is not None else None
                lines[j]=changed
                replay(j)
                unchanged=pos is None or projected[pos]==previous
                lines[j]=original
                replay(j)
                stats["probes"]+=1
                if unchanged:
                    values[k].append(v)
                    stats["hidden"]+=1
        if not show:
            stats["omitted_rows"]+=b-a
    boundaries=sorted(set(grp)|{len(lines)})
    for a,b in zip(boundaries,boundaries[1:]):
        missing=sum(j not in keep for j in range(a,b))
        if not missing:continue
        values=groups[a]
        output.append(notice(a,b,values,missing))
        stats["named"]+=sum(map(len,values.values()))
    stats["protected"]=len(must)
    if stats["hidden"]!=stats["named"]:raise AssertionError("unreported omission")
    if audit is not None:audit.update(stats)
    header=("SHORTENED. Omitted ranges give lexical counts and extrema, not complete records. "
            "Words include names. Check the original for hidden values." if len(keep)<len(lines)
            else "Complete text. Line endings normalized.")
    return header+"\n"+"\n".join(output)+"\n"

def cli(argv):
    ap=argparse.ArgumentParser(prog="wjnscript audit",description=__doc__)
    ap.add_argument("file",type=Path)
    ap.add_argument("--task",default="")
    ap.add_argument("--stats",action="store_true")
    args=ap.parse_args(argv)
    try:
        audit={}
        result=render(args.file.read_bytes().decode("utf8"),args.task,audit)
        sys.stdout.buffer.write(("Full text: "+str(args.file)+"\n"+result).encode())
        if args.stats:print(audit,file=sys.stderr)
    except (ValueError,OSError) as e:
        print("error:",e,file=sys.stderr)
        return 1
    return 0
if __name__=="__main__":sys.exit(cli(sys.argv[1:]))
