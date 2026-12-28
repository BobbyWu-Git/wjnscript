"""Build round-one encodings from aligned bilingual proposition sets."""
from collections import Counter,defaultdict
import re,json,subprocess,functools,sys
from counters import counts,NAMES
from synthesize import B
from acting import block,legend

TAGS="GFSDBNURMXLTACKO"
ROLES=dict(zip(TAGS,"goal fact source done blocked negative unknown tentative must forbidden limit next request if cause order".split(),strict=True))
TAGS="".join(ROLES)
BASIC=" ".join(k+"="+v for k,v in ROLES.items())+". S source:claim. C/K left=>right. O earlier>later."
DESIGNS=["ascii","chinese","mixed","group","column","alias","phrase","slots"]
BASE=["english","ultra","wenyan-ultra","json","toon"]
def read():
    data=[]
    for n in range(6):
        for line in (B/f"pairs{n}.txt").read_text(encoding="utf8").splitlines():
            if not line:continue
            if line.isdigit():
                data.append([])
                assert int(line)==len(data)
            else:
                k,a,z=line.split("|")
                assert k in ROLES and a.isascii() and ";" not in line
                data[-1].append((k,a,z))
    assert len(data)==30
    return data

@functools.lru_cache(None)
def cost(t):
    c=counts(t)
    return max(c),sum(c)
def mixed(k,a,z):
    return min((a,z),key=lambda s:cost(";"+k+s+";"))
def group(rows):
    d=defaultdict(set)
    for k,t in rows:d[k].add(t)
    return [(k,sorted(d[k])) for k in TAGS if k in d]

def alias(text,phrases):
    seq=re.findall(r"[A-Za-z]{3,}(?: [A-Za-z]{3,}){0,2}" if phrases else r"[A-Za-z]{4,}", text)
    keys=[w for w,n in Counter(seq).most_common() if n>=2]
    defs=[]
    for w in keys[:18]:
        id="$"+str(len(defs))
        if w not in text or len(text.split(w))<3:continue
        new=text.replace(w,id)
        if cost(id+"="+w+";"+new)<cost(text):
            defs.append(id+"="+w)
            text=new
    return ";".join(defs+[text])

def rendering(rows,mode):
    chosen=[(k,a if mode=="ascii" else z if mode=="chinese" else mixed(k,a,z)) for k,a,z in rows]
    groups=group(chosen)
    s=";".join(k+t for k,ts in groups for t in ts)
    if mode=="group":s="|".join(k+";".join(ts) for k,ts in groups)
    if mode=="column":s="".join(k*len(ts) for k,ts in groups)+"|"+";".join(t for _,ts in groups for t in ts)
    if mode in ("alias","phrase"):s=alias(s,mode=="phrase")
    if mode=="slots":s="|".join(";".join(dict(groups).get(k,[])) for k in TAGS)
    return s
def instruction(mode):
    more={"group":" | starts a role, ; repeats it.","column":" Role letters before | match ; separated bodies in order.",
          "alias":" $i=word declares a substitution.","phrase":" $i=phrase declares a substitution.",
          "slots":" | separates role slots in listed order, ; repeats."}
    return BASIC+more.get(mode,"")
def write(mode,values,info=""):
    if info:(B/f"{mode}.legend").write_text(info+"\n",encoding="utf8")
    for n in range(6):
        rows=values[5*n:5*n+5]
        wire="\n---\n".join(rows) if mode in ("json","toon") else "\n".join(f"{5*n+i+1:02} {s}" for i,s in enumerate(rows))
        (B/f"{mode}{n}.txt").write_text(wire+"\n",encoding="utf8")
    assert allrows(mode)==values

def allrows(mode):
    return [x for n in range(6) for x in block(mode,n)]
def summary(mode):
    rows=allrows(mode)
    return counts(legend(mode)+"\n".join(rows))
def data_baselines(data):
    objects=[[{"role":ROLES[k],"claim":t} for k,t,z in rows] for rows in data]
    js="""import {encode,decode} from '@toon-format/toon';import {readFileSync} from 'node:fs';
    import assert from 'node:assert/strict';const data=JSON.parse(readFileSync(0,'utf8'));
    console.log(JSON.stringify(data.map(x=>{let y=encode(x);assert.deepEqual(decode(y),x);return y})))"""
    toon=json.loads(subprocess.check_output(["node","--input-type=module","-e",js],input=json.dumps(objects).encode()))
    write("json",[json.dumps(x,separators=(",",":")) for x in objects])
    write("toon",toon)
if __name__=="__main__":
    data=read()
    data_baselines(data)
    for mode in DESIGNS:write(mode,[rendering(x,mode) for x in data],instruction(mode))
    for mode in BASE+DESIGNS:print(mode,summary(mode))
