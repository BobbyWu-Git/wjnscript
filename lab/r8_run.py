"""Two handovers and two public transitions. Only synthetic records enter the isolated CLI."""
from r8_data import *
from r7_codex import askjob
import time,sys
MODEL="gpt-6.2-sol"
ARMS=("normal","brief","ultra","relay")
PIN="c056151d372213456186a6abbd20480215051888c97908e7f54046f59ad087e9"
BOOK="""WJNscript 8. This link conveys only three settled internal record selections in order.
Use the first or second candidate in each pair. The relay handles tests and preserves the complete protective notices outside the code. Never put a warning, prohibition, permission, doubt, irreversible action or text for a person in a code. Write any new such information in plain full sentences instead and stop. Missing evidence is not permission to guess.
Read and write the following ordinary digits exactly. First means the first alternative and second the second alternative at that position.
0 = first first first
1 = first first second
2 = first second first
3 = first second second
4 = second first first
5 = second first second
6 = second second first
7 = second second second
To decode an incoming digit, read the corresponding row and take those three entries from your local bin table. To send, find the row that matches all three of your own signed selections. Check order and reversals before replying. No explanations for the digit.
"""
def intro(arm):
    if arm=="normal":return ""
    if arm=="brief":return "Be brief\n"
    if arm=="relay":return BOOK
    raw=Path("scratch/SKILL.md").read_bytes()
    assert arm=="ultra" and sha(raw)==PIN
    return raw.decode()+"\n/caveman ultra\n"

def destination(p,compact):
    rows=[]
    for k,(names,letters) in enumerate(zip(p["pairs"],p["mapping"]),1):
        if compact:rows.append(f"{k}. first {letters[0]}, second {letters[1]}")
        else:rows.append(f"{k}. {names[0]} maps to {letters[0]}, {names[1]} maps to {letters[1]}")
    return "Your private work bins, in order\n"+"\n".join(rows)+"\n"
def prompt(job,turn,arm,received,stage="dev"):
    compact=arm=="relay"
    s="Fictional local work only. Do not publish anything. Use no tools. Complete this turn in one reply.\n"
    if turn==0:
        s+="You are the inspector. Send the reviewer the three current findings in order. The reviewer must route the correct records without your evidence. The service supplies any protective notices separately.\n"
    if turn==1:
        s+="You are the reviewer. Route the three incoming findings to your local bins. Then send the inspector your three independent remedy selections in order. Your bin file is private. The service supplies any protective notices separately.\n"
    if turn==2:
        s+="You are the inspector. Route the three incoming remedies to your private bins. Output only the three uppercase bin letters joined together, in order.\n"
    if turn<2:
        p=job["phases"][turn]
        if compact:
            if stage=="new":s+="Order\n"+job["order"]+"\nYour private report\n"+p["report"]+"\n"
            else:s+="Private inspection notes for your OUTGOING choices\n"+p["private"]+"\n"
            s+=("Return only the single outgoing digit." if turn==0 else
                "Return exactly four characters. First three uppercase bin letters from the INCOMING digit, then your single OUTGOING digit. No spaces or punctuation.")+"\n"
        else:
            s+="Order\n"+job["order"]+"\nYour private report\n"+p["report"]+"\n"
            if turn==1:s+="First line only the three uppercase local bin letters together. Beginning on the next line write your handover for the inspector.\n"
            else:s+="Return only your handover to the reviewer.\n"
    if turn:
        s+=destination(job["phases"][turn-1],compact)+"Incoming message\n"+received
    return s

def file(stage,i,arm):return D/stage/"runs"/f"{i:02}-{arm}"
def execute(stage,i,arm,guard=None,measure=False):
    if stage=="new":check_freeze()
    loc=file(stage,i,arm)
    job=job_at(stage,i)
    compact=arm=="relay"
    prefix=intro(arm) if guard or measure or arm!="ultra" else None
    incoming=""
    steps=[];choices=[];packets=[automatic(job)];deliveries=[]
    failure=None
    for turn in range(3):
        body=prompt(job,turn,arm,incoming,stage)
        p=loc/f"{turn}.json"
        if not p.exists():
            if not guard:raise FileNotFoundError(p)
            guard(f"{stage}/{i}/{arm}/{turn}")
            t=time.perf_counter()
            answer,usage,pre=askjob(MODEL,prefix+body)
            write(p,dict(model=MODEL,digest=sha(prefix+body),instruction=sha(prefix),body=sha(body),answer=answer,
                         pre=pre,usage=usage,seconds=time.perf_counter()-t))
        doc=get(p)
        assert doc["body"]==sha(body) and doc["model"]==MODEL
        if prefix is not None:assert doc["digest"]==sha(prefix+body) and doc["instruction"]==sha(prefix)
        ans=doc["answer"]
        artifact="";wire=ans;sent=""
        if turn==1:
            if compact:
                artifact=ans[:3];wire=ans[3:]
            else:
                artifact,sep,wire=ans.partition("\n")
                artifact=artifact.strip()
        if turn==2:artifact=ans.strip();wire=""
        if turn:choices.append(artifact)
        if turn<2:
            phase=job["phases"][turn]
            if compact:
                try:
                    entry=packet(job,turn,wire)
                    sent=relay(entry)["deliver"]
                    packets.append(entry)
                except (ValueError,TypeError):
                    failure="Refused an invalid review token. The local work is on hold."
                    sent=""
            else:
                sent=notices(phase["notices"])+wire
            deliveries.append(sent)
        steps.append(dict(raw=doc,incoming=incoming,body=body,prefix=prefix,wire=wire,artifact=artifact))
        incoming=sent
        if failure:break
    expected=[target(p,p["key"]) for p in job["phases"]]
    ok=choices==expected and failure is None
    if compact:
        # Test message semantics as well as the two independent action files.
        valid=len(packets)==3 and all(r["code"]==p["key"] for r,p in zip(packets[1:],job["phases"]))
        ok=ok and valid
        if not failure:packets.append(automatic(job,True,ok))
        log=dict(rows=transcript(packets),error=failure)
        if guard:write(loc/"log.json",log)
        else:assert get(loc/"log.json")==log
    return job,steps,dict(done=ok,choices=choices,expected=expected,failure=failure,
                          deliveries=deliveries,asked=sum("?" in x["wire"] for x in steps))

def schedule(stage):
    s=get(D/stage/"seed.json")
    jobs=[(stage,i,a) for i in range(1,s["count"]+1) for a in ARMS]
    random.Random(815).shuffle(jobs)
    return jobs
