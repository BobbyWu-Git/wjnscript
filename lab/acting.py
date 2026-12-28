"""Rebuild the five decisions for every case. Live mode is an explicit opt-in."""
import hashlib,json,os,random,re,subprocess,sys,tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from synthesize import B,source
from quiz import ask

A=B/"answers"
MODELS={"Sol":"gpt-6.2-sol","Astra":"gpt-6.3-astra","Haiku":"claude-haiku-5-5"}
WEIGHT=[1,2,1,1,2]
INTRO="""Five unrelated fictional handovers. Decide only from each record. For each choose A, B or C for the five questions in order. Reason carefully about bans, conditions and arithmetic. No tools. Reply only five lines, each exactly five letters, one line per case, no numbers or explanations.
"""
def quiz():
    rng=random.Random(8027)
    for n in range(6):
        out=[]
        for title,note,*questions in source(n):
            lines=[]; key=""
            assert len(questions)==5
            for q in questions:
                prompt,ok,b,c=q.split("|")
                options=[ok,b,c]
                assert len(set(options))==3
                rng.shuffle(options)
                key+="ABC"[options.index(ok)]
                lines.append(prompt+" "+" ".join(letter+") "+word for letter,word in zip("ABC",options)))
            out.append(("\n".join(lines),key))
        yield out

def block(arm,n):
    if arm in ("json","toon"):
        return (B/f"{arm}{n}.txt").read_text(encoding="utf8").strip().split("\n---\n")
    lines=(B/f"{arm}{n}.txt").read_text(encoding="utf8").strip().splitlines()
    assert len(lines)==5,(arm,n,len(lines))
    for i,line in enumerate(lines,5*n+1):
        assert line.startswith(f"{i:02} "),(arm,i,line[:20])
    return [x[3:] for x in lines]

def legend(arm):
    p=B/(arm+".legend")
    return p.read_text(encoding="utf8").strip()+"\n" if p.exists() else ""

def task(arm,n):
    q=list(quiz())[n]
    rows=block(arm,n)
    assert len(rows)==5
    return INTRO+legend(arm)+"\n".join(f"Case {i+1}\n{record}\n{q[i][0]}\n" for i,record in enumerate(rows))

def haiku(text):
    # Count invocations before launch. File creation is atomic across restarts.
    location=Path("scratch/haiku-count")
    location.mkdir(parents=True,exist_ok=True)
    for i in range(1,61):
        try:
            (location/str(i)).touch(exist_ok=False)
            break
        except FileExistsError:pass
    else:raise RuntimeError("Claude invocation cap")
    keep="PATH HOME USERPROFILE LOCALAPPDATA APPDATA SYSTEMROOT TEMP TMP TMPDIR COMSPEC PATHEXT LANG WINDIR PROGRAMFILES".split()
    env={k:v for k,v in os.environ.items() if k.upper() in keep}
    with tempfile.TemporaryDirectory() as d:
        proc=subprocess.run(["claude","-p","--model",MODELS["Haiku"],"--safe-mode","--no-session-persistence",
          "--tools","","--strict-mcp-config","--disable-slash-commands","--output-format","json"],
          input=text.encode(),capture_output=True,cwd=d,timeout=170,env=env)
    if proc.returncode:
        try:why=json.loads(proc.stdout).get("result","")
        except Exception:why=proc.stderr.decode(errors="replace")
        raise RuntimeError("Haiku failed "+str(proc.returncode)+" "+str(why)[:210])
    obj=json.loads(proc.stdout)
    actual=list(obj["modelUsage"])
    assert len(actual)==1 and actual[0].startswith(MODELS["Haiku"]),actual
    assert not obj.get("is_error") and obj["num_turns"]==1
    usage={k:int(obj["usage"].get(k,0)) for k in ("input_tokens","cache_creation_input_tokens","cache_read_input_tokens","output_tokens")}
    usage["reported_model"]=actual[0]
    return obj["result"],usage

def path(model,arm,n):
    return A/f"{model}-{arm}-{n}.json"

def test(job):
    model,arm,n=job
    p=path(*job)
    if p.exists():return
    text=task(arm,n)
    answer,usage=haiku(text) if model=="Haiku" else ask(MODELS[model],text)
    data=dict(model=MODELS[model],arm=arm,batch=n,digest=hashlib.sha256(text.encode()).hexdigest(),answer=answer,usage=usage)
    with p.open("x",encoding="utf8") as f: json.dump(data,f,indent=2)
    print(p.name,"saved",len(answer),flush=True)

def score(model,arm):
    hit=[0]*5
    logs=[]
    raw=0
    for n,q in enumerate(quiz()):
        d=json.loads(path(model,arm,n).read_text(encoding="utf8"))
        assert d["digest"]==hashlib.sha256(task(arm,n).encode()).hexdigest()
        assert (d["model"],d["arm"],d["batch"])==(MODELS[model],arm,n)
        raw+=sum(d["usage"].get(k,0) for k in ("input_tokens","cache_creation_input_tokens","cache_read_input_tokens"))
        rows=d["answer"].strip().upper().splitlines()
        for i,(_,key) in enumerate(q):
            row=re.sub(r"\s+","",rows[i]) if i<len(rows) else ""
            if not re.fullmatch("[ABC]{5}",row):logs.append((n,i,row))
            for j,k in enumerate(key):
                hit[j]+=int(row[j:j+1]==k)
    return hit,sum(hit),sum(a*b for a,b in zip(hit,WEIGHT)),raw,logs

def live(model,arms):
    jobs=[(model,a,n) for a in arms for n in range(6)]
    random.Random(9823).shuffle(jobs)
    for job in jobs:test(job)

if __name__=="__main__":
    if sys.argv[1]=="live":
        A.mkdir(exist_ok=True)
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(lambda model:live(model,sys.argv[3:]),sys.argv[2].split(",")))
    else:
        for a in sys.argv[1:]:
            for m in MODELS:
                print(m,a,score(m,a))
