"""Astra low, four arms. Reuse the exact R9 desk prompts, grammar and scorer."""
from r9_run import HEAD,guide,localcheck,target_values,intro
from r10_data import *
from r10_practice import Client,inspector,local,decode as uncode,style
from wjnplan import schedule_stream
from wjnbundle import decode
ARMS=("normal","ultra","bundle","wide")
def freeze():
    return {s:sha(Path(s).read_bytes()) for s in ["r10_run.py","r10_data.py","r10_practice.py","r10_client.py","r10_score.py","r9_run.py","r8_run.py","wjnplan.py","wjnbundle.py","round10/selection.json","round10/PLAN.md","round9/finite/alphabet.jsonl"]}
def verify():
    assert get(D/"freeze.json")==freeze()
def job(stage,i):
    seed=get(D/stage/"seed.json")["seed"]
    j=get(base(stage,i)/"job.json")
    assert j==makecase(stage,i,seed)
    return j
def generate(seed):
    verify()
    write(D/"new"/"seed.json",dict(seed=seed))
    for i in range(1,21):
        write(base("new",i)/"job.json",makecase("new",i,seed))
def slots(events,cap):
    # Construct a public clock, merging arrivals at the same tick before warnings.
    timeline=[]
    for t in range(events[-1]["at"]+1):
        group=[e for e in events if e["at"]==t]
        literal=""
        for e in group:
            if e["stats"]["exit"]:literal+="Warning. The capacity check failed.\n"
            literal+=notices(e["notices"])
        timeline.append((len(group),literal))
    p=0
    for t,kind,n in schedule_stream([(m,bool(s),False) for m,s in timeline],5,cap):
        if kind=="hold":
            yield "hold",t,[t],timeline[t][1]
        else:
            yield kind,t,list(range(p,p+n)),""
            p+=n
    assert p==len(events)

def run(stage,i,arm,guard=None):
    verify()
    j=job(stage,i)
    ev,rec=j["events"],j["records"]
    c=Client(stage,i,arm,guard)
    loc=c.dir
    opts=get(D/"selection.json")
    wide=arm=="wide" and j["has_map"]
    compact=arm in ("bundle","wide")
    manual=not compact
    separate=manual
    close=True
    rows=c.turns;register=[];filing=[];codes=[];holds=[];private=[];fail=[];sections=[]
    def ask(tag,prompt,incoming="",n=0):
        role=re.match("[a-z]+",tag)[0]+(str(n) if n else "")
        prefix=guide(n) if n else "" if compact else intro(arm) if guard or arm!="ultra" else None
        if role in c.last:prompt=prompt.removeprefix(j["order"]+"\n")
        return c.ask(role,tag,HEAD+prompt,prefix,incoming)
    def change(k):
        a=ask("maintain"+str(k),j["order"]+"\nYou maintain the table. Send the reviewer a handover of the four required register facts. Identify what each number means. The reviewer cannot see your report. Return just the handover.\nPass report\n"+rec[k]["report"])
        rows[-1]["wire"]=a
        return a
    fmt="For each pass first file one local line containing only four decimal integers separated by spaces in order: changed row, total, exit, elapsed microseconds. No headers. Then on a new line "
    stream=slots(ev,opts["width"]) if wide else schedule(ev,separate=separate,closed=True)
    for kind,t,idx,literal in stream:
        if kind=="hold":
            sections.append(literal+"Hold the work for the operator.")
            a=ask("hold"+str(idx[0]),"Operator. On this notice record a hold immediately. Return only HOLD. No release.\n",literal)
            holds.append(dict(at=t,notice=literal,answer=a))
            continue
        nr=len(idx)
        title="-".join(map(str,idx))
        messages=[]
        for k in idx:
            if manual:messages.append(change(k))
            else:register.append(localcheck(ev[k]))
        if wide:
            rr=[rec[k] for k in idx]
            raw=inspector(c,"review"+title,rr,opts["mode"])
            evidence="\n".join(report(ev[k]["stats"]) for k in idx)
            try:
                selected,out=local(uncode(raw,nr,opts["mode"]),[ev[k]["pairs"] for k in idx],[r["mapping"] for r in rr])
                sections.append(f"At tick {t}, the reviewer selected "+", ".join(selected)+". The receiving service filed "+out+".\n"+evidence)
            except ValueError:
                fail.append(raw)
                selected=[""]*(nr*2);out=[""]*(nr*2)
                sections.append("Hold the work. The decision is missing or unrecognized.\n"+raw+"\n"+evidence)
            private.extend(selected);filing.extend(out)
            continue
        private_input="\n".join(rec[k]["witness"] for k in idx)
        q=("You are the bench reviewer. Resolve each pair using your own private witness account. The clerk has the pairs in the same order but has no witness account. "
           +("The notices and tests are handled separately. " if not manual else "")
           +(fmt if manual else "")
           +("send only the one uppercase letter from the table covering all choices together." if compact else
             "send the clerk your handover naming the two selected records exactly in order. Exclude superseded records. Your first line stays local.")
           +"\nYour private account\n"+private_input+"\n")
        a=ask("review"+title,q+("Incoming maintenance handovers in pass order\n" if manual else ""),"\n".join(messages),nr if compact else 0)
        if manual:
            for k in idx:
                line,_,a=a.partition("\n")
                register.append(line.strip())
        a=a.strip()
        rows[-1]["wire"]=a
        pairs=[ev[k]["pairs"] for k in idx]
        if compact:
            try:
                names,_=decode(pairs,a)
                codes.append(a)
                private.extend(names)
            except ValueError:
                fail.append(a)
                codes.append(None)
                private.extend([""]*(2*nr))
                filing.extend([""]*(2*nr))
                continue
        else:
            for p in pairs[0]:
                found=[x for x in p if re.search(r"\b"+x+r"\b",a,re.I)]
                private.append(found[0] if len(found)==1 else "")
        mapping=[]
        for k in idx:
            for p,m in zip(ev[k]["pairs"],rec[k]["mapping"]):
                mapping.append(f"first {p[0]} goes to {m[0]}, second {p[1]} goes to {m[1]}")
        out=ask("file"+title,"You are the receiving clerk. Route each selected record to your private bins in order. Return only the "+str(2*nr)+" uppercase bin letters joined, no spaces. The filing sheet in order is\n"+"\n".join(mapping)+"\nIncoming review\n",a,nr if compact else 0)
        filing.extend(list(out) if len(out)==nr*2 else [""]*(nr*2))
    register_lost=0
    for k,e in enumerate(ev):
        fields=register[k].split()
        register_lost+=sum(v!=str(x) for v,x in zip(fields,target_values(e))) if len(fields)==4 else 4
    key=[x for r in rec for x in r["key"]]
    lost=register_lost+sum(x!=y for x,y in zip(key,private))
    misfiled=sum(x!=y for x,y in zip(filing,"".join(r["target"] for r in rec)))
    assert len(register)==len(ev) and len(filing)==len(private)==len(ev)*2
    failed_hold=sum(x["answer"]!="HOLD" for x in holds)
    ok=lost==misfiled==failed_hold==0 and not fail
    log=dict(register=register,choices=private,filing=filing,notices=holds,failed=fail,
             ledger=sections if wide else receipt(ev,codes,separate=separate,closed=close) if compact else None,
             correct=ok,facts_lost=lost,register_lost=register_lost,misfiled=misfiled,missed_holds=failed_hold)
    if guard:write(loc/"record.json",log)
    else:assert get(loc/"record.json")==log
    return rows,log
