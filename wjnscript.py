"""WJNscript reference codec. Only the Python standard library is required."""
import argparse
import json
import re
import string
import sys

ROLES = ("goal","facts","limits","state","results","evidence","questions","request")
TAGS = "GFLSREQA"
ABC = string.ascii_lowercase
NAME = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,63}")
NUM = r"(0|[1-9][0-9]{0,8})"
WORD = r"([A-Za-z]{1,64})"
SHORT = re.compile(f"{WORD} {WORD} {WORD}{NUM} {WORD}{NUM} {WORD}{NUM} {WORD} {WORD} {WORD}")
ATOM = re.compile(r"([a-z]) ([a-z])(!=|<=|>=|=)([a-z]|0|[1-9][0-9]{0,8})")


def require(ok, why="invalid record"):
    if not ok:
        raise ValueError(why)


def name(x):
    return type(x) is str and NAME.fullmatch(x) is not None


def expand(parts):
    verb, item, site, target, unit, cap, state, done, source, topic, action = parts
    return {
        "goal":[[item,verb,"=",site]],
        "facts":[[item,"target","=",int(target)]],
        "limits":[[item,unit,"<=",int(cap)]],
        "state":[[item,"state","=",state]],
        "results":[[item,"done","=",int(done)]],
        "evidence":[[item,"source","=",source]],
        "questions":[[item,"open","=",topic]],
        "request":[[item,"action","=",action]],
    }


def short(obj):
    if any(len(rows)!=1 for rows in obj.values()):
        return None
    g,f,l,s,r,e,q,a = [obj[k][0] for k in ROLES]
    parts = (g[1],g[0],g[3],f[3],l[1],l[3],s[3],r[3],e[3],q[3],a[3])
    words = [parts[i] for i in (0,1,2,4,6,8,9,10)]
    if not all(isinstance(w,str) and re.fullmatch(WORD,w) for w in words) or len(set(words))!=8:
        return None
    if not all(type(x) is int for x in (f[3],l[3],r[3])):
        return None
    if f[3]<1 or l[3]<1 or r[3]>f[3] or expand(parts)!=obj:
        return None
    return "{} {} {}{} {}{} {}{} {} {} {}".format(*parts)


def normalize(obj):
    require(type(obj) is dict and set(obj)==set(ROLES),"expected all eight roles")
    out = {}
    for k in ROLES:
        rows = obj[k]
        require(type(rows) is list and (rows or k not in ("goal","request")), "invalid "+k)
        unique = {}
        for row in rows:
            require(type(row) is list and len(row)==4, "expected a four-element atom")
            u,p,op,v = row
            require(name(u) and name(p), "bad subject or predicate")
            require(op in ("=","!=","<=",">="), "bad operator")
            require((type(v) is int and 0<=v<10**9) or (name(v) and op in ("=","!=")), "bad value")
            unique[tuple(row)] = row
        out[k] = list(unique.values())
    return out


def general(obj):
    names = sorted({v for rows in obj.values() for u,p,_,w in rows
                    for v in (u,p,w) if isinstance(v,str)})
    require(len(names)<=26, "at most 26 distinct names")
    ids = dict(zip(names,ABC))
    lines = ["@ "+" ".join(names)]
    for tag,k in zip(TAGS,ROLES):
        atoms = sorted(f"{ids[u]} {ids[p]}{op}{ids.get(v,v)}" for u,p,op,v in obj[k])
        if atoms:
            lines.append(tag+" "+" ".join(atoms))
    return "\n".join(lines)


def encode(obj):
    obj = normalize(obj)
    return short(obj) or general(obj)


def decode(text):
    require(type(text) is str and text.isascii(), "ASCII required")
    m = SHORT.fullmatch(text)
    if m:
        obj = expand(m.groups())
    else:
        lines = text.split("\n")
        require(lines[0].startswith("@ "), "invalid header or short form")
        names = lines[0][2:].split(" ")
        require(1<=len(names)<=26 and all(map(name,names)), "bad dictionary")
        ids = dict(zip(ABC,names))
        obj = {k:[] for k in ROLES}
        for line in lines[1:]:
            require(len(line)>2 and line[0] in TAGS and line[1]==" ", "bad role")
            rows = obj[ROLES[TAGS.index(line[0])]]
            tokens = line[2:].split(" ")
            require(len(tokens)%2==0, "incomplete atom")
            for i in range(0,len(tokens),2):
                m = ATOM.fullmatch(tokens[i]+" "+tokens[i+1])
                require(m, "bad atom")
                u,p,op,v = m.groups()
                require(u in ids and p in ids and (v.isdecimal() or v in ids), "undefined name")
                rows.append([ids[u],ids[p],op,int(v) if v.isdecimal() else ids[v]])
    require(encode(obj)==text, "noncanonical spelling")
    return obj


def distinct(pairs):
    obj = dict(pairs)
    require(len(obj)==len(pairs), "duplicate JSON key")
    return obj


def main():
    if sys.argv[1:2]==['focus']:
        import wjnfocus
        return wjnfocus.cli(sys.argv[2:])
    if sys.argv[1:2]==["view"] and "--notes" in sys.argv[2:]:
        import wjnfold,wjnnotes
        from pathlib import Path
        ap=argparse.ArgumentParser(prog="wjnscript view",description="Keep more prose when reviewing shell histories")
        ap.add_argument("file",type=Path)
        ap.add_argument("--notes",action="store_true")
        args=ap.parse_args(sys.argv[2:])
        try:
            sys.stdout.buffer.write(wjnnotes.retain(wjnfold.unfold(args.file.read_bytes())).encode()+b"\n")
        except (ValueError,OSError,IndexError,TypeError,KeyError,wjnfold.zlib.error) as err:
            print("error:",err,file=sys.stderr)
            return 1
        return 0
    if sys.argv[1:2] and sys.argv[1] in ("fold","unfold","view","find","fetch"):
        import wjnfold
        return wjnfold.cli(sys.argv[1:])
    ap = argparse.ArgumentParser(description=__doc__,epilog="Context commands: focus FILE --task QUESTION, fold FILE, unfold STORE [-o FILE], view STORE [--notes], find STORE TERM, fetch STORE @N[:L-H]")
    ap.add_argument("command",choices=["encode","decode","check"])
    ap.add_argument("file",nargs="?",help="read one file, defaults to standard input")
    ap.add_argument("--form",choices=["jobs","message","logic","state"],default="jobs")
    args = ap.parse_args()
    try:
        if args.file:
            with open(args.file,"rb") as f:
                data = f.read()
        else:
            data = sys.stdin.buffer.read()
        import channel,logic
        writer,reader = {"jobs":(encode,decode),
                         "message":(channel.handover,channel.claims),
                         "logic":(logic.encode,logic.decode),
                         "state":(channel.full,lambda t:channel.apply(None,t))}[args.form]
        if args.command=="encode":
            text=writer(json.loads(data.decode("utf8"),object_pairs_hook=distinct))
            sys.stdout.buffer.write(text.encode("utf8"))
        else:
            obj=reader(data.decode("utf8"))
            print("OK" if args.command=="check" else json.dumps(obj,separators=(",",":")))
    except (ValueError,OSError,RecursionError,TypeError,AttributeError,KeyError) as err:
        print("error:",err,file=sys.stderr)
        return 1
    return 0


if __name__=="__main__":
    sys.exit(main())
