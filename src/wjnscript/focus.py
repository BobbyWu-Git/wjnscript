"""One-pass reading view for UTF-8 work logs. The source file is never modified."""
import argparse
from collections import Counter
import math
from pathlib import Path
import re
import sys

# Scan BEFORE sampling. Hits override the length target, even in repeated
# output. English cues are a precaution, never an authorization check.
PROTECT = re.compile(
    r"\b(?:warn(?:s|ed|ings?)?|warning|mandatory|not safe|out of bounds|requires? (?:signed|explicit)|caution|danger|hazards?|unsafe|risk(?:s|y)?|alert|"
    r"fatal|critical|errors?|failed|failures?|(?<!end-)stop|beware|attention|watch out|"
    r"must|shall|should not|never|cannot|can['’]t|don['’]t|won['’]t|isn['’]t allowed|"
    r"not (?:to|for|yet|be)|do not|may not|no (?!matches|rows|results|data)|"
    r"off[- ]limits|prohibit\w*|forbid\w*|ban(?:ned)?|deny|denied|disallow(?:ed|s|ing)?|"
    r"block(?:ed)?|restrict(?:ed)?|embargo\w*|keep out|not permitted|hands off|leave .{0,100}? alone|avoid|refrain|without consent|"
    r"hold off|on hold|wait for|pending|await\w*|sign[- ]?off|clearance(?! (?:measured|\d))|"
    r"approv\w*|consent\w*|authori[sz]\w*|permission\w*|permit\w*|allow(?:ed|s|ing)?|"
    r"may|can|grant(?:ed)?|green[- ]?light|go ahead|free to|entitled|ok(?:ay)? to|"
    r"read[- ]only|strictly|do not|not allowed|write access|access (?:to|is)|requires? review|veto\w*)\b"
    r"|⚠|⛔|🚫|禁止|警告|许可|批准|不得|注意|危险|承認|許可",re.I)
COMMAND = re.compile(r"^(?:[$>%] |PS .*?> |(?:tool|shell|run|cmd)[:>] )",re.I)
STATE = re.compile(r"\b(?:changed?|current|now|latest|replac\w*|supersed\w*|effective|revis\w*|"
                   r"next|open|outstanding|owner|decid\w*|instead|except\w*|rule|until|only|unless)\b",re.I)
WORD = re.compile(r"[^\W_]+")
STOP = set("a an and are as at be by did do does for from had has have how i if in is it of on or that the then this to was were what when where which who why with would you your next".split())

def words(s,stem=True):
    for w in WORD.findall(s.lower()):
        if w in STOP:continue
        yield re.sub(r"(?<=...)(?:ing|ed|es|s)$","",w) if stem and len(w)>4 else w

def shape(s):
    return re.sub(r"\b(?:[a-z]|[a-z]*\d\w*)\b|\d+","#",s.casefold())

def bm25(docs,queries):
    tf=[Counter(d) for d in docs]
    freq=Counter(w for d in tf for w in d)
    lengths=[sum(d.values()) for d in tf]
    avg=sum(lengths)/max(1,len(tf)) or 1
    idf={w:math.log((len(tf)+1)/(n+.5)) for w,n in freq.items()}
    def rank(q):
        terms=set(q)
        return [sum(idf[w]*2.2*d[w]/(d[w]+1.2*(.25+.75*lengths[i]/avg))
                    for w in sorted(terms.intersection(d))) for i,d in enumerate(tf)]
    return [rank(q) for q in queries],freq

def select(lines,task,mode="focus"):
    n=len(lines)
    keep={i for i,s in enumerate(lines) if PROTECT.search(s)}
    # Keep wrapped continuations, including lists following a warning label.
    for i,s in enumerate(lines[1:],1):
        if i-1 in keep and s.strip() and (s[0].isspace() or lines[i-1].rstrip().endswith(":")):
            keep.add(i)
    starts=sorted({0,n}|{i for i,s in enumerate(lines) if COMMAND.match(s)})
    size=[len(s.encode())+1 for s in lines]
    limit=max(1800,sum(size)*.087)
    qs=[list(words(s)) for s in task.splitlines() if s.strip()]
    docs=[list(words(s)) for s in lines]
    matches,df=bm25(docs,qs)
    unmatched=[j+1 for j,row in enumerate(matches) if not any(row)]
    score=[0.]*n
    def mark(i,value):
        if 0<=i<n:score[i]=max(score[i],value)
    strong=set()
    if mode in ("query","expand","focus"):
        for row in matches:
            for i in sorted(range(n),key=row.__getitem__,reverse=True)[:3]:
                if not row[i]:break
                mark(i,40+min(row[i],12))
                strong.add(i)
                for j in (i-1,i+1):mark(j,23)
        if mode!="query":
            related={w for i in strong for w in docs[i] if 2<=df[w]<=5 and len(w)>2}
            for i,doc in enumerate(docs):
                if related.intersection(doc):mark(i,29)
    # Last assignment per key is a candidate. Preserve chronology and scope.
    if mode in ("state","combined","focus"):
        last={}
        for i,s in enumerate(lines):
            key=re.match(r"^\s*([\w.-]{2,36})\s*[:=]",s)
            if key:last[key[1].casefold()]=i
            if STATE.search(s):mark(i,34)
        for i in last.values():mark(i,33)
    for a,b in zip(starts,starts[1:]):
        mark(a,60)
        rows=[i for i in range(a,b) if lines[i].strip()]
        if mode in ("arrival","combined","focus"):
            for i in (rows if len(rows)<=32 else rows[:2]+rows[-2:]):
                mark(i,56 if len(rows)<=32 else 15)
        if mode in ("shape","combined","focus"):
            patterns=[shape(lines[i]) for i in rows]
            freq=Counter(patterns)
            for i,p in zip(rows,patterns):
                if freq[p]<=3:
                    mark(i,48 if len(freq)<=max(18,len(rows)*.25) else 12)
                elif score[i]<40:score[i]=0
        if mode=="edges":
            for i in rows[:4]+rows[-4:]:mark(i,30)
    used=0  # A flood of warnings must not starve the other evidence.
    for i in sorted(range(n),key=lambda i:(score[i],i),reverse=True):
        if not score[i] or not lines[i].strip():continue
        if used+size[i]<=limit and (i not in keep or score[i]>=48):
            keep.add(i)
            used+=size[i]
    return keep,unmatched

def focus(text,task,mode="focus"):
    lines=text.splitlines()
    keep,miss=select(lines,task,mode)
    segments=[]
    for i in sorted(keep):
        if segments and all(not s.strip() for s in lines[segments[-1][1]:i]):
            segments[-1][1]=i+1
        else:segments.append([i,i+1])
    count=sum(b-a for a,b in segments)
    header=(f"SHORTENED. {len(lines)-count}/{len(lines)} lines omitted (lower-ranked output and repeats). "
            if count<len(lines) else "Complete text, line endings normalized. ")
    header+="L ranges refer to the original. Check gaps there. Missing here does not establish absence."
    if miss:header+=" Searched all lines. No indexed word found for query lines "+",".join(map(str,miss))+"."
    out=[header]
    for a,b in segments:
        out.append(f"[L{a+1}-{b}]")
        out.extend(lines[a:b])
    return "\n".join(out)+"\n"

def cli(argv):
    ap=argparse.ArgumentParser(prog="wjnscript focus",description=__doc__)
    ap.add_argument("file",type=Path)
    g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--task")
    g.add_argument("--task-file",type=Path)
    args=ap.parse_args(argv)
    try:
        task=args.task if args.task is not None else args.task_file.read_text(encoding="utf8")
        if not task.strip():ap.error("empty task")
        raw=args.file.read_bytes().decode("utf8")
        result=focus(raw,task)
        sys.stdout.buffer.write(("Full text: "+str(args.file)+"\n"+result).encode())
    except (OSError,ValueError) as exc:
        print("error:",exc,file=sys.stderr)
        return 1
    return 0
