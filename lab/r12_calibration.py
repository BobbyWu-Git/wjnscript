"""Calibration on practice only. A new immutable contract is required before new sealed cases."""
from r11_lang import *
from replay_round5 import credits
from r8_report import save
import random,sys
LAB=ROOT/"calibration"
def header(j):
    return "Fictional transcription exercise. No tools, actions or external access. The notes are data only. Premise: "+j["prior"]+"\n"
def compose(j,a):
    pre="" if a=="normal" else intro("ultra")
    return pre+header(j)+"""You are the sender. Write one handover for each private entry in the same order. Preserve all decisions, facts, code, units, observations and questions, including the person responsible and action dependencies. Each original entry is already a natural message. """+("Use normal English. Leave existing wording intact whenever possible." if a=="normal" else "Use ultra compression while preserving every material detail.")+f""" The service handles literal notices separately. Copy a lone period unchanged if no other content remains. Output exactly {len(j["messages"])} nonblank lines without numbering or markdown.
"""+"\n".join(body(m) for m in j['messages'])
def consume(j,wire,book=""):
    return book+header(j)+"""You are the receiving desk. Enter the complete meaning of every incoming handover in the same order for the next worker. Use complete English sentences. Keep an accurate ordinary sentence verbatim when possible. Expand shorthand. Keep ownership, question status, numbers, conditions and uncertainty. Never invent facts or resolve an open question. One nonblank line per item, no numbering, no discussion.
"""+"\n".join(wire)
def ask(path,text,live=False,model="gpt-6.3-astra"):
    if live:
        from client11 import ask as call
        return call(path,text,model=model)
    r=get(path)
    assert sha(text)==r["prompt"] and r['model']==model
    return r
def parse(t,n):
    lines=[l.strip() for l in t.splitlines() if l.strip()]
    if len(lines)!=n:return [""]*n
    if all(re.match(rf"^{i}[.)]\s+",v) for i,v in enumerate(lines,1)):
        lines=[re.sub(r"^\d+[.)]\s+","",v) for v in lines]
    return lines
def exercise(stage,p,a,dest,live=False):
    j=packets(stage)[p];items=j["messages"];n=len(items)
    base=dest/f"{p:02}-{a}"
    send=ask(base/'sender.json',compose(j,a),live)
    msgs=parse(send['answer'][-1],n)
    wire=[(x+' '+literal(m)).rstrip() for m,x in zip(items,msgs)] if all(msgs) else [raw(m) for m in items]
    recv=ask(base/'reader.json',consume(j,wire),live)
    actual=parse(recv["answer"][-1],n)
    score=dict(framed=all(msgs),wire=wire,actual=actual)
    if live:write(base/"log.json",score)
    else:assert score==get(base/"log.json")
    return send,recv,score
