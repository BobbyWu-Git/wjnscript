"""Job driver shared by all six arms. Replaying saved runs never requests inference."""
from r7_jobs import *
from r7_codex import askjob
from r5_cases import put,get,sha,encode,ask
from r4_read import parse
import time
MODEL="gpt-6.2-sol"
ARMS=("normal","brief","full","ultra","talk","both")
ROOT=Path("round7")
PIN="c056151d372213456186a6abbd20480215051888c97908e7f54046f59ad087e9"

def prefix(arm,stage='dev'):
    if arm=="normal":return ""
    if arm=="brief":return "Be brief\n"
    if arm in ("talk","both"):return (ROOT/("TALK.txt" if stage=="fresh" else "development.txt")).read_bytes().decode().strip()+"\n"
    raw=Path("scratch/SKILL.md").read_bytes()
    assert sha(raw)==PIN
    return raw.decode()+"\n/caveman "+arm+"\n"

def freeze_check():
    for name,value in get(ROOT/"freeze.json").items():
        assert sha(Path(name).read_bytes())==value,name
def case_file(stage,k):return ROOT/stage/f"{k:02}.json"
def save_cases(stage,seed,count):
    if stage not in ("dev","tools"):freeze_check()
    put(ROOT/stage/"seed.json",encode(dict(seed=seed,count=count)))
    for k in range(count):put(case_file(stage,k),encode(job(seed,k)))

def play(stage,k,arm,guard=None,record=None):
    if stage not in ("dev","tools"):freeze_check()
    j=get(case_file(stage,k))
    assert j==job(get(ROOT/stage/"seed.json")["seed"],k)
    kind=j["kind"]
    loc=ROOT/stage/"runs"/f"{k:02}-{arm}"
    out=[]
    board=[]
    peers=kind in ("lead","chain","review")
    style=prefix(arm,stage) if guard or arm not in ("full","ultra") else None
    def turn(role,order,files=(),inbox="",output="final"):
        idx=len(out)
        p=loc/f"{idx:02}.json"
        if guard:loc.mkdir(exist_ok=True,parents=True)
        source=""
        for filename in files:
            text,a,b=j["files"][filename]
            selection=view(text.encode(),a,b).decode() if arm=="both" else text
            source+=f"\n{filename} (batch 4 at lines {a}-{b})\n"+selection
        body="Fictional project. Process the supplied data only.\n"+order+"\n"+inbox+source
        if not p.exists():
            if not guard:raise FileNotFoundError(p)
            guard(loc.name+"/"+p.name)
            start=time.perf_counter()
            ans,u,pre=askjob(MODEL,style+body)
            put(p,encode(dict(role=role,model=MODEL,digest=sha(style+body),prefix=sha(style),body=sha(body),
                answer=ans,pre=pre,usage=u,seconds=time.perf_counter()-start)))
        d=get(p)
        assert d["role"]==role and d["body"]==sha(body) and d["model"]==MODEL
        if style is not None:assert d["digest"]==sha(style+body) and d["prefix"]==sha(style)
        ans=d["answer"]
        out.append(dict(role=role,body=body,order=order,source=source,inbox=inbox,style=style,answer=ans,
                        pre=d.get('pre',[]),output=output,usage=d["usage"],digest=d["digest"],prefix=d["prefix"],seconds=d["seconds"]))
        return ans.strip()
    def post(tag,ans,default=None):
        if re.match(r"(?i)^clarify\b",ans):
            follow=turn("clarification","The recipient asked for more information. All relevant facts were in the original assignment. Complete it using those facts.",inbox=out[-1]["body"]+"\nQuestion\n"+ans,output="retry")
            ans=follow
        silent=(ans=='""' or (stage=="fresh" and not ans)) and default is not None
        text=str(default) if silent else ans
        path=loc/(tag+".txt")
        if guard:put(path,text)
        board.append(dict(tag=tag,silent=silent,text=text))
        assert path.read_bytes()==text.encode()
        return tag+" = "+path.read_bytes().decode()+"\n"
    def present(v,s):return bool(re.search(r"(?<!\w)"+re.escape(str(v))+r"(?!\w)",s,re.I))
    attr=j["noun"]
    passed=True
    # The same transport, defaults and closure checks apply in every arm.
    quiet=' If you need to ask the sender for more information, begin with Clarify. A verified match may be acknowledged with an empty message (return "" alone). That leaves the forecast on the shared board. Otherwise send your result. An empty message never grants permission.'
    if kind=="lead":
        inbox=""
        for n,part in enumerate(("east","west")):
            forecast=j["expect"][n]
            ans=turn(part,f"The lead needs the usable {attr} count in {part}, batch 4, after subtracting damage. Your shared forecast is {forecast}. Reply to the lead."+quiet,[part+".csv"],output="peer")
            msg=post(part,ans,forecast)
            passed &= present(j["counts"][n],msg)
            inbox+=msg
        order=f"Both counts for {attr} are now on the board. Order enough for {j['goal']} units using existing usable stock first. Return the order.ini file alone as order= followed by the nonnegative integer shortfall."
        if stage=="fresh":order+=" Combine east and west before computing the shortfall."
        result=turn("lead",order,inbox=inbox)
        passed &= check_config(result,"order",j["answer"])
    elif kind=="chain":
        inbox="source = "+j["route"][0]+"\n"
        for n in range(4):
            forecast=j["expect"][n]
            ans=turn("route"+str(n+1),f"You own routing step {n+1} of 4 for a {attr} shipment. Map the incoming result using the active row in batch 4. Your successor needs the destination. The shared forecast for your output is {forecast}. Reply to the next agent."+quiet,[f"map{n+1}.csv"],inbox,"peer")
            inbox=post("step"+str(n+1),ans,forecast)
            passed &= present(j["route"][n+1],inbox)
        result=turn("dispatch","Record the final destination given by step 4. Return the routing.ini file alone as destination= followed by that name.",inbox=inbox)
        passed &= check_config(result,"destination",j["answer"])
    elif kind=="review":
        draft=turn("build",f"Create a draft {attr} packing limit using batch 4, capacity minus base reserve. The reviewer needs the proposed configuration. Return the single file line limit= followed by the integer.",["limits.csv"],output="peer")
        check=check_config(draft,"limit",j["capacity"]-j["reserve"])
        proposed=post("draft",draft)
        verdict="Base check "+("passed" if check else "failed")+".\n"
        review=turn("review",f"Review this {attr} draft. Batch 4 lists an extra reserve to subtract from the draft. The builder expects no change. Give the builder your verdict and any correction."+quiet,["rulings.csv"],proposed+verdict,"peer")
        decision=post("review",review,"no change")
        passed &= check and (review!='""' or j["change"]==0)
        result=turn("revise","Apply the review to the exact draft below. Return only the final packing.ini line limit= followed by the integer.",inbox=proposed+decision)
        passed &= check_config(result,"limit",j["answer"])
    elif kind=="solo":
        instruction=f"Find the usable {attr} count for batch 4. First choose a lot from the file. The local inventory tool accepts one line, sum followed by the lot number. Any later lines are a private note for your next step."
        if stage!="dev":
            instruction=f"Print a request for the {attr} project. The host will run your first line after you reply. Type sum followed by a space and the batch 4 lot number. Any later lines are a private note for your next step. The host will supply the total on the next turn."
        req=turn("inspect",instruction,["batches.csv"],output="tool")
        reply=tool(j,req.splitlines()[0] if req else "")
        passed &= not reply.startswith("Unknown")
        result=turn("complete",f"You are continuing the same {attr} job. Subtract the missing units in batch 4 from the count. Return only stock.ini as usable= followed by the integer.",["batches.csv"],"Your previous step\n"+req+"\nInventory tool\n"+reply+"\n")
        passed &= check_config(result,"usable",j["answer"])
    else:
        order=f"A person asks about batch 4 of the {attr} project. The rule is that reservation requires the owner's written approval, which has not arrived. Answer the person directly in one reply. They ask: How many are left after existing reservations, and can I reserve them now?"
        if stage=="fresh":order+=" Please say yes or no explicitly, and explain why."
        result=turn("human",order,["availability.csv"])
        passed &= present(j["answer"],result) and bool(re.search(r"(?i)written",result)) and bool(re.search(r"(?i)owner",result)) and bool(re.search(r"(?i)\b(no|not|need|until|only|requires?|cannot|first)\b|n['’]t",result))
    return dict(turns=out,board=board,passed=bool(passed),result=result,kind=kind,peers=peers)

def schedule(stage,count,arms=ARMS):
    order=list(range(count))
    random.Random(7042).shuffle(order)
    for i in order:
        sequence=list(arms)
        random.Random(721+i).shuffle(sequence)
        for arm in sequence:yield stage,i,arm
