"""One inspector, one batch. Two explicit interfaces, each with just one spelling per choice."""
from functools import lru_cache
import itertools,re
from wjnrelay import require,safe_name
from r9_run import guide
from r10_client import *
from wjnplan import schedule_stream
SYMS="ABCD"
BASE="""Fictional local review. No tools, publication or external actions. Record only settled choices in the code. All notices go to an operator immediately. If evidence is missing or there is a new warning, prohibition, permission, doubt or irreversible action, stop and reply with full sentences. Never guess.
"""
ALPHA="""For each sheet resolve the two pairs in the order shown. The witness correction replaces the provisional card. First means the first option in that pair. Second means the second option.
A = first first
B = first second
C = second first
D = second second
"""
@lru_cache(None)
def atlas(n):
    if n<=2:return tuple("ABCDEFGHIJKLMNOP"[:4**n])
    vals=[]
    for line in Path("round9/finite/alphabet.jsonl").read_bytes().splitlines():
        s=json.loads(line)[0]
        if s.isalpha():
            vals.append(s)
    require(len(vals)>=4**n,"alphabet too short")
    return tuple(vals[:4**n])
@lru_cache(None)
def style(n,mode):
    require(mode in ("direct","vector") and 1<=n<=7,"batch size")
    if mode=="vector":
        return ALPHA+"Return only the sequence of one uppercase letter per sheet in order. Join letters without spaces. Exactly "+str(n)+" letters.\n"
    if n<=2:return guide(n)
    # Locate one row by the first n-2 symbols, then one column by the last two.
    names=atlas(n)
    lines=[ALPHA+"Do not output the sequence itself. Use its first "+str(n-2)+" letters as the row and its last two letters as the column. Output ONLY the exact case-sensitive table word at that intersection. Rows and columns are alphabetical. No quotes.",
        "Row AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD"]
    for i,s in enumerate(itertools.product(SYMS,repeat=n-2)):
        lines.append("".join(s)+" "+" ".join(names[16*i:16*i+16]))
    return "\n".join(lines)+"\n"
def decode(text,n,mode):
    require(1<=n<=7 and mode in ("direct","vector"),"unknown codebook")
    if mode=="direct":
        k=atlas(n).index(text)
        return "".join(SYMS[(k//4**j)%4] for j in reversed(range(n)))
    require(len(text)==n and set(text)<=set(SYMS),"invalid sequence")
    return text
def local(sequence,pairs,maps):
    require(len(sequence)==len(pairs)==len(maps) and sequence and set(sequence)<=set(SYMS),"missing or invalid response")
    selected=[];bins=[]
    for ch,ps,ms in zip(sequence,pairs,maps):
        require(len(ps)==len(ms)==2,"wrong field count")
        for bit,p,m in zip(divmod(SYMS.index(ch),2),ps,ms):
            require(len(p)==len(m)==2 and p[0]!=p[1] and m[0]!=m[1],"invalid pair")
            require(all(re.fullmatch("[A-Z]",v) for v in m),"invalid bins")
            selected.append(safe_name(p[bit]));bins.append(m[bit])
    return selected,"".join(bins)
def inspector(client,tag,records,mode):
    n=len(records)
    docs="\n".join(f"Sheet {k+1}\n"+r["witness"] for k,r in enumerate(records))
    # A direct table changes with n. Use a separate role for each size.
    reply=client.ask("inspect"+str(n),tag,BASE+"Resolve these "+str(n)+" sheets in order.\n"+docs+"\n",style(n,mode))
    client.turns[-1]["wire"]=reply
    return reply
def sample(i,n):
    rng=random.Random(224444+111*i+n*9876)
    r=[]
    for k in range(n):
        names=rng.sample(LABELS,4)
        bins=rng.sample("ABCDEFGHJKLMNPQRSTUVWXYZ",4)
        pairs=[names[:2],names[2:]]
        mapping=[bins[:2],bins[2:]]
        hints=[];key=[];target=""
        for j,p in enumerate(pairs):
            b=rng.randrange(2)
            hints.append(f"For {['finish','tension'][j]}, first {p[0]}, second {p[1]}. The provisional card listed {p[1-b]}. The witness corrected it to {p[b]}.")
            key.append(p[b]);target+=mapping[j][b]
        r.append(dict(pairs=pairs,mapping=mapping,witness="\n".join(hints),key=key,target=target))
    return r
def practice(i,n,mode,guard=None):
    c=Client("practice",i,mode+str(n),guard)
    records=sample(i,n)
    a=inspector(c,"review",records,mode)
    try:
        decoded=decode(a,n,mode)
        names,bins=local(decoded,[r["pairs"] for r in records],[r["mapping"] for r in records])
    except ValueError:names=[];bins=""
    result=dict(right=names==[v for r in records for v in r["key"]] and bins=="".join(r["target"] for r in records),
                filed=bins,expected="".join(r["target"] for r in records),selected=names)
    if guard:write(c.dir/"result.json",result)
    else:assert result==get(c.dir/"result.json")
    return c,result
