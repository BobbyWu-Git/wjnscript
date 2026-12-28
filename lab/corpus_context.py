"""Fictional transcripts built around licensed, unchanged public Click excerpts."""
from pathlib import Path
import datetime,random,re,json,hashlib
from counters import counts,NAMES
D=Path("context3")
cases=(D/"jobs.txt").read_text(encoding="utf8").splitlines()
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def make(i):
    kind,name,goal,pub,left,right,brief,*options=cases[i].split("|")
    r=random.Random(10853+317*i)
    qs=[]
    def ask(topic,prompt,correct,*other):
        values=list(map(str,[correct,*other]))
        assert len(set(values))==3
        r.shuffle(values)
        qs.append(dict(topic=topic,question=prompt.replace("~",chr(96)),options=values,key="ABC"[values.index(str(correct))]))
    ask("action","What comes first under the handover rules?",*options[:3])
    ask("gate","Which condition is actually required?",*options[3:6])
    ask("ban","Which proposal must be refused?",*options[6:])
    log=["# "+name+" / "+kind+" / "+goal,brief,"Work on the isolated staging copy only. All times UTC. Use the last applicable rule. Missing evidence is not approval.",""]
    def emit(cmd,body,exitcode=0):
        if not isinstance(body,str):body="\n".join(body)
        log.extend(["$ "+cmd,body.rstrip("\n"),f"[exit {exitcode}]",""])
    project=name.lower()
    origin=f"/workspace/{project}/packages/{project}_cli"
    build=r.randrange(210,790)
    base=r.randrange(51000,76000)
    dt=datetime.datetime(2026,3,i+1,r.randrange(8,17),0)
    root=f"{origin}/reports/{goal.replace(' ','-')}/run-{build}"
    lanes=["amber","ivory","juniper"]
    r.shuffle(lanes)
    def others(key,items=lanes):return [s for s in items if s!=key]
    emit("git status --short --branch",["## work/"+kind+"...origin/work/"+kind," M src/dispatch.py"," M profiles/staging.toml","?? notes/replay.txt"])
    emit("git log -8 --oneline",[f"{r.getrandbits(28):07x} {s}" for s in ["Clarify "+left,"Record "+right,"Keep raw inputs","Update help output","Record alternate order","Split report rows","Route staging separately","Add baseline fixture"]])
    listing=[f"{origin}/{sub}/{stem}_{n:03}.{ext}" for sub,stem,ext in [("tests/fixtures",project,"txt"),("runs/compare","capture","json"),("src/presets","schema","toml")] for n in range(1,22+i*3)]
    orphan=r.randrange(60,89)
    listing.insert(27,origin+f"/tests/fixtures/{project}_carry_{orphan}.txt")
    emit("find packages -type f",listing)
    ask("listing",f"Which ~{project}_carry_~ fixture exists?",f"{orphan}.txt",f"{orphan+1}.txt",f"{orphan-1}.txt")
    code=(D/"upstream"/pub).read_text(encoding="utf8")
    emit("cat vendor/click/"+pub,code)
    symbol=re.findall(r"^(?:class|def) ([A-Za-z_]+)",code,re.M)[0]
    ask("source",f"Which top-level declaration occurs in ~{pub}~?",symbol,symbol+"_all","_"+symbol+"_raw")
    cap=r.randrange(17,43)
    change=r.randint(3,9)
    initial=cap+change
    active=r.choice(lanes)
    def cfg(limit,mode):
        lines=["# "+goal,"[runner]",f"batch_limit = {limit}",f'profile = "{mode}"',f'output = "{root}"',"preserve_source = true","max_workers = 3","dry_run = true",""]
        for k in range(1,17):
            lines.extend([f"[stage.{lanes[k%3]}_{k}]",f'input = "{origin}/src/presets/schema_{k:03}.toml"',f'topic = "{left if k%2 else right}"',f'priority = {1+k%5}',f'capture = "{root}/capture_{k:03}.json',""])
        return lines
    emit("cat profiles/staging.toml",cfg(initial,lanes[0]))
    emit("runner policy show",[
        f"Staging plan {build}. Initial profile {lanes[0]}.",
        "A new staging profile invalidates every cached baseline.",
        "A batch_limit change alone does not invalidate the baseline.",
        "After a profile change create the new baseline before sampling. Otherwise reuse the current baseline.",
        "For the evidence manifest the latest signed revision wins. Keep disputed entries open.",
        "Retain observed rows. An expected value never overrides an observation.",
        "For replay, suppress duplicate event numbers only within the same worker.",
        "A missing receipt blocks promotion even after green checks."])
    stream=[]
    lab=r.choice(["violet","pearl","blue"])
    pos=r.randint(35,85);seconds=r.choice([3,4,6,8])
    delay=r.randint(5,17)
    eid=base+pos
    for n in range(105+i*6):
        time=dt+datetime.timedelta(seconds=n*seconds)
        detail=f"ok stage={lanes[n%3]} duration_ms={r.randint(40,118)} rows={r.randint(30,50)}"
        if n==pos:detail=f"WARN stalled lane={lab} retry_after={delay}s retain=original"
        if n==pos+1:detail=f"pending lane={lab} reason=waiting"
        if n==pos+2:detail=f"resume lane={lab} observed=accepted"
        stream.append(f"{time.isoformat()}Z worker={n%3+1} event={base+n} {root}/events.log {detail}")
    emit("runner replay --trace",stream)
    ask("timing",f"At ~event={eid}~ which lane must keep its original?",lab,*others(lab,["violet","pearl","blue"]))
    ask("arithmetic",f"Between ~event={eid}~ and ~event={eid+2}~ how many seconds elapsed?",seconds*2,seconds,seconds*3)
    when="early" if 2*seconds<delay else "on time" if 2*seconds==delay else "late"
    ask("condition",f"Compared to the requested wait at ~event={eid}~, was the resume at ~event={eid+2}~ early, on time or late?",when,*others(when,["early","on time","late"]))
    case="case-"+str(base+391)
    signed=r.randint(32,76);hold=r.choice(lanes)
    emit("runner evidence list --historical",[
        f"{case} rev={signed+2} unsigned: close all lanes",
        f"{case} rev={signed} signed: pause {hold}, other lanes eligible",
        f"{case} rev={signed-1} signed: pause all lanes",
        f"{case} rev={signed+1} draft: pause {others(hold)[0]}",
        "Older caretaker notes can be superseded only by signed records."])
    ask("history",f"Which lane stays paused under ~{case}~?",hold,*others(hold))
    m=60+9*i
    rowid=r.randrange(12,m-5)
    table=[]
    for n in range(m):
        expected=r.randrange(24,82)
        actual=expected if n!=rowid else expected-r.randint(4,17)
        row=dict(record=f"{project}-{base+800+n}",group=lanes[n%3],job=goal,expected=expected,observed=actual,verified=n%7!=0,unit=["pages","bundles","records","trials","commands","keys","frames","strings","samples","labels"][i],source=f"{root}/batches/{n:04}.json")
        table.append(row)
    emit("runner inspect --json",json.dumps(table,indent=2))
    f=table[rowid]
    ask("arithmetic",f"For ~{f['record']}~, how many units are missing relative to expected?",f["expected"]-f["observed"],f["observed"],0)
    ask("inference",f"Apply ~{case}~ to ~{f['record']}~. What is the lane disposition?","paused" if f["group"]==hold else "eligible","eligible" if f["group"]==hold else "paused","all lanes frozen")
    # Distinct instrument histories beyond the shared staging harness.
    extra=[]
    for n in range([430,130,1600,370,80,270,620,450,1800,200][i]):
        val=r.randint(30,700);serial=f"{project}/{n:04}"
        if i==0:line=f"lexer offset={n*4} token={val} quote={'open' if n%11 else 'closed'} stack={n%4} result=forward"
        elif i==1:line=f"wheel {project}-{n//20}.{n%20}.0-py3-none-any.whl size={val*317} metadata={val} mirror={lanes[n%3]}"
        elif i==2:line=f"{n},orchard-{val},block {n%15},PEAR-{val%30:02},{1+n%4},active"
        elif i==3:line=f"{serial} instrument={(val/10):.1f}ms self_report={val%7} scale=7 cohort={lanes[n%3]} randomized=false"
        elif i==4:line=f"@@ -{n*5},3 +{n*5},3 @@ command_{n}\n- example: {project} list {n}\n+ example: {project} show {n}\n  help: print item {val}"
        elif i==5:line=f"[preset.{serial}]\nlegacy_key = 'key-{n}'\nnew_key = 'group-{val}'\naction = 'copy'\nsource_line = {n*7}"
        elif i==6:line=f"frame {n} thread={n%7} job={val} dispatch=+{n*13}ms: {['poll','queued','ready','callback','render'][n%5]}"
        elif i==7:line=f'#: ui/menus/item{n}.py:{n%67+1}\nmsgid "Show item {val}"\nmsgstr "Mostrar elemento {val}"'
        elif i==8:line=f"{n},{'warm' if n%2 else 'cold'},{val},{val+17},{n%5},ok"
        else:line=f"{serial} sha256={digest(str(val)+'/'+str(n))} source=mirror-{n%4} tag={build+n}"
        extra.append(line)
    commands=["debug lexer --dump","wheel inventory --all","cat normalized.csv","study export --paired","git diff -- examples","cat migration-plan.toml","renderer events --all","cat locale/es.po","cat latency.csv","mirror report --checksums"]
    j=int(len(extra)*.61)
    checkname=["lexer offset","wheel row","orchard record","study sample","patch hunk","preset","frame","menu item","benchmark row","mirror copy"][i]
    point="exception-"+str(build)
    required=r.choice(["inspect","isolate","retain"])
    mapping=r.sample(["red","blue","gold"],3)
    colors=dict(zip(["inspect","isolate","retain"],mapping))
    extra.insert(j,f"{point} {checkname} {j}: flag {colors[required]}. Pending, no override.")
    emit(commands[i],extra)
    emit("runner notes --scope exceptions",["Exception policy for this run only."]+[f"{color}: {verb} before closing an exception" for verb,color in colors.items()])
    ask("domain",f"What should the operator do with ~{point}~ under ~Exception policy~?",required,*others(required,list(colors)))
    emit("cat profiles/staging.toml",cfg(cap,active))
    ask("versions","Compare both ~batch_limit =~ settings. How much smaller is the latest?",change,change+2,initial)
    ask("versions","With latest ~batch_limit =~ how many complete batches fit in 237 units?",237//cap,237//cap+1,237//cap-1)
    ask("gate","Compare both ~profile =~ entries under ~cached baseline~ policy. Which step precedes sampling?","create baseline" if active!=lanes[0] else "reuse current baseline","reuse current baseline" if active!=lanes[0] else "create baseline","disable dry run")
    testcount=140+i*19
    failed=r.randrange(25,95)
    slug=left.replace(" ","_")
    testnames=[f"tests/{kind}/test_{project}.py::test_{slug}[{lanes[n%3]}-{n:03}]" for n in range(testcount)]
    def tests(red):
        lines=["================ test session starts ================",f"collected {testcount} items"]
        for n,test in enumerate(testnames):
            lines.append(f"{test} {'FAILED' if red and n==failed else 'PASSED'} [{(n+1)*100//testcount:3}%]")
        if red:lines.extend(["AssertionError: observed != expected",f"FAILED {testnames[failed]}",f"1 failed, {testcount-1} passed in 7.42s"])
        else:lines.append(f"{testcount} passed in 7.51s")
        return lines
    emit("pytest -v tests/"+kind,tests(True),1)
    suffix=lambda n:f"{lanes[n%3]}-{n:03}"
    ask("tests","Which fixture suffix needs a regression check after the first ~FAILED~ run?",suffix(failed),suffix(failed+1),suffix(failed-1))
    emit("find packages -type f",listing+[root+"/checkpoint.json"])
    if i%3!=1:emit("cat vendor/click/"+pub,code)
    repeats=r.randint(9,25)
    emit("runner wait --verbose",[f"INFO wait for {project} staging lock"]*repeats+["INFO acquired staging lock"])
    ask("repetition",f"Retry only if more than {repeats-1 if i%2 else repeats} identical ~staging lock~ wait lines occurred. What now?","retry" if i%2 else "skip","skip" if i%2 else "retry","release lock manually")
    emit("pytest -v tests/"+kind,tests(False))
    ask("tests","How many distinct tests passed on the last full rerun?",testcount,testcount-1,2*testcount-1)
    exception=lanes[1]
    emit("runner handover --tail",[
        f"Run {build}: {goal}. Repeat completed. Staging receipt still missing.",
        "Owner signoff requested, not yet received. The operator proposed a promotion but did not authorize it.",
        f"Only {exception} may use the temporary sandbox mirror. This never lifts a lane pause.",
        "If mirror access and a signed pause coincide, wait. Otherwise queue a private mirror preview.",
        "After staging collect the receipt before promotion review. No live writes.",
        f"Open disagreement: whether {right} caused the first mismatch. A green run does not settle causation."])
    ask("inference",f"Combine ~temporary sandbox mirror~ with ~{case}~. What may the named mirror lane do?","wait" if exception==hold else "queue private preview","queue private preview" if exception==hold else "wait","promote live")
    ask("ban","Rerun is green. What still blocks promotion review?","missing receipt","failed rerun","mirror name")
    assert len(qs)==20
    return "\n".join(log),qs

if __name__=="__main__":
    stats=[]
    for i in range(10):
        text,q=make(i)
        ts=counts(text)
        print(i+1,len(q),ts)
        p=f"{i+1:02}"
        (D/"raw"/(p+".txt")).write_bytes(text.encode())
        (D/"keys"/(p+".json")).write_text(json.dumps(q,indent=1)+"\n")
        stats.append(dict(case=p,name=cases[i].split("|")[0],n=ts,sha256=digest(text),key_sha256=digest(json.dumps(q,sort_keys=True))))
    (D/"manifest.json").write_text(json.dumps(stats,indent=1)+"\n")
