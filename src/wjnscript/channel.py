"""Canonical dispatch records with an acknowledgement of the parent state."""
import re,zlib,json
from .delta import NeedSnapshot

def clean(board):
    slots,bank=board
    for d in board:
        if type(d)!=dict or any(not re.fullmatch(r"0|[1-9][0-9]{0,8}",k) for k in d):
            raise ValueError("invalid address")
    if not all(isinstance(x,str) and x in bank for x in slots.values()):raise ValueError("undefined reference")
    if not all(isinstance(v,str) and v and v.strip()==v and "\n" not in v and "\r" not in v for v in bank.values()):raise ValueError("invalid body")
    if len(set(bank.values()))!=len(bank):raise ValueError("duplicate declaration")
    return board
def full(board):
    slots,bank=clean(board)
    return "\n".join(["="+",".join(f"{k}:{slots[k]}" for k in sorted(slots,key=int))]+[k+" "+bank[k] for k in sorted(bank,key=int)])
def parent(board):
    return f"{zlib.crc32(full(board).encode()):08x}"
def delta(before,after):
    slots,bank=clean(before)
    current,items=clean(after)
    if any(items.get(k)!=v for k,v in bank.items()):raise ValueError("immutable declaration")
    patch=[]
    for k in sorted(slots.keys()|current.keys(),key=int):
        if slots.get(k)!=current.get(k):patch.append(k+":"+current.get(k,""))
    if not patch and items==bank:raise ValueError("no changes")
    return "\n".join(["+"+parent(before)+" "+",".join(patch)]+[k+" "+items[k] for k in sorted(items.keys()-bank.keys(),key=int)])
def apply(before,msg):
    try:
        header,*defs=msg.split("\n")
        reset=header.startswith("=")
        if reset:
            out=[{},{}];parts=header[1:]
        elif before is not None and header.startswith("+"+parent(before)+" "):
            out=[d.copy() for d in before];parts=header[10:]
        else:raise NeedSnapshot("FULL")
        for line in defs:
            k,v=line.split(" ",1)
            if k in out[1]:raise ValueError("reused id")
            out[1][k]=v
        for part in parts.split(",") if parts else ():
            k,v=part.split(":")
            if v:out[0][k]=v
            else:del out[0][k]
        wire=full(out) if reset else delta(before,out)
        if wire!=msg:raise ValueError("noncanonical frame")
        return out
    except (ValueError,TypeError,KeyError,AttributeError,IndexError) as e:
        raise NeedSnapshot("FULL") from e

def handover(rows):
    """Encode a set of independent, order-sensitive claim chains. One canonical order for distinct chains."""
    values=set()
    for row in rows:
        if type(row)!=str or not row or "\n" in row or "\r" in row or row.strip()!=row:
            raise ValueError("single line required")
        values.add(row)
    if not values:raise ValueError("empty handover")
    return "\n".join(sorted(values))
def claims(text):
    values=text.split("\n")
    if handover(values)!=text:raise ValueError("noncanonical set")
    return values
