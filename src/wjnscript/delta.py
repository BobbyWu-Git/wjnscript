"""A set-valued channel. One frame is one message. Cached bodies are private to the session."""
import json,zlib

class NeedSnapshot(ValueError):
    pass

def check(state):
    # Accidental divergence check only. Both the active set and the body dictionary matter.
    raw=json.dumps(state,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
    return format(zlib.crc32(raw),"08x")

def snapshot(state):
    return "="+json.dumps(state,sort_keys=True,ensure_ascii=False,separators=(",",":"))

def changes(before,after):
    old,cache=before
    new,bank=after
    gone=sorted(set(old)-set(new))
    changed={k:v for k,v in new.items() if old.get(k)!=v}
    defs={k:v for k,v in bank.items() if cache.get(k)!=v}
    return "+"+check(before)+json.dumps([gone,changed,defs],sort_keys=True,ensure_ascii=False,separators=(",",":"))

def receive(state,frame):
    try:
        if frame.startswith("="):
            out=json.loads(frame[1:])
            if snapshot(out)!=frame:raise NeedSnapshot("noncanonical snapshot")
        elif frame.startswith("+") and state and frame[1:9]==check(state):
            gone,patch,defs=json.loads(frame[9:])
            out=[state[0].copy(),state[1].copy()]
            for key in gone:del out[0][key]
            out[0].update(patch)
            out[1].update(defs)
            if frame!=changes(state,out):raise NeedSnapshot("noncanonical update")
        else:raise NeedSnapshot("FULL")
        if not isinstance(out,list) or len(out)!=2 or not all(isinstance(v,dict) for v in out):raise NeedSnapshot("bad shape")
        active,bank=out
        if not all(isinstance(v,str) for v in bank.values()):raise NeedSnapshot("bad dictionary")
        if not all(type(v) is str and v in bank for v in active.values()):raise NeedSnapshot("missing declaration")
        return out
    except (IndexError,KeyError,ValueError,TypeError,AttributeError) as e:
        raise NeedSnapshot("FULL") from e
