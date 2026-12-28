"""Optional typed form. The default handover stream has no tags."""
from decimal import Decimal
import re

ROLES=("goal","fact","source","done","blocked","negative","unknown","tentative",
       "must","forbidden","limit","next","request","if","cause","order")
OPS={"source":":","if":"=>","cause":"=>","order":">"}
def split(role,s):
    if role not in OPS:return [s]
    return s.split(OPS[role],-1 if role=="order" else 1)

def encode(obj):
    if not isinstance(obj,dict) or not obj or set(obj)-set(ROLES):
        raise ValueError("unknown or missing role")
    fields=[]
    for role in ROLES:
        members=set()
        clauses=obj.get(role,[])
        if type(clauses)!=list:raise ValueError("expected a set of clauses")
        for row in clauses:
            if type(row)!=list or not row or not all(type(s)==str and s.strip()==s and s and not re.search(r"[;\r\n|]",s) for s in row):
                raise ValueError("invalid operand")
            if role in OPS and len(row)<2:raise ValueError("binary relation requires operands")
            s=OPS.get(role,"").join(row)
            if split(role,s)!=row:raise ValueError("ambiguous relation")
            members.add(s)
        fields.append(";".join(sorted(members)))
    if not any(fields):raise ValueError("empty record")
    return "|".join(fields)
def decode(text):
    fields=text.split("|")
    if len(fields)!=len(ROLES):raise ValueError("expected 16 slots")
    obj={role:[split(role,t) for t in body.split(";")] for role,body in zip(ROLES,fields) if body}
    if encode(obj)!=text:raise ValueError("noncanonical relation set")
    return obj

def derive(obj,observed):
    """Least fixed point of explicit implications. Tentative and sourced claims do not enter implicitly."""
    encode(obj)
    base=set(observed)|{t[0] for role in ("fact","done") for t in obj.get(role,[])}
    while True:
        extra={b for a,b in obj.get("if",[]) if a in base}
        if extra<=base:break
        base|=extra
    neg={row[0] for row in obj.get("negative",[])}
    return base,base & neg

def bound(amount,op,threshold):
    a,b=Decimal(str(amount)),Decimal(str(threshold))
    if not a.is_finite() or not b.is_finite() or op not in ("<","<=","=",">=",">","!="):
        raise ValueError("finite numbers and one comparator required")
    return {"<":a<b,"<=":a<=b,"=":a==b,">=":a>=b,">":a>b,"!=":a!=b}[op]
