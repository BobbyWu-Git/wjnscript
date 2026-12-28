"""Small preselection pilots, synthetic development records only. No generated code runs."""
from r5_wide import *
from r4_writer import read as authored
from r5_cases import get
from replay_round5 import credits
from r4_read import MODELS
from wjnfocus import PROTECT
import sys, textwrap, inspect, hashlib, subprocess, shutil, os, tempfile
from PIL import Image,ImageFont,ImageDraw

X=Path("round5/pilots")
MODES=["repair","page","sidecar","batch","notes","advance","source"]
# CLI image option is the sole difference from the standard call.
def pictured(model,text,pages):
    import quiz
    exe=shutil.which("codex.cmd" if os.name=="nt" else "codex")
    env={k:v for k,v in os.environ.items() if k.upper() in {"PATH","HOME","USERPROFILE","APPDATA","LOCALAPPDATA","SYSTEMROOT",
               "TEMP","TMP","TMPDIR","COMSPEC","PATHEXT","LANG","CODEX_HOME","WINDIR","PROGRAMFILES","XDG_CONFIG_HOME",
               "XDG_RUNTIME_DIR"}}
    with tempfile.TemporaryDirectory() as d:
        args=[exe,"exec","--ignore-user-config","--ephemeral","--skip-git-repo-check",
              "--sandbox","read-only","--model",model,"--json","--color","never",
              "-c","project_doc_max_bytes=0","-c",'model_reasoning_effort="low"',
              "-c",'web_search="disabled"']
        for opt in ["shell_tool","apps","computer_use","plugins","memories","multi_agent"]:
            args.extend(["--disable",opt])
        for p in pages:args.extend(["--image",str(p.resolve())])
        run=subprocess.run(args+["-"],cwd=d,input=text.encode(),capture_output=True,timeout=240,env=env)
    ev=[json.loads(x) for x in run.stdout.decode().splitlines()]
    replies=[e["item"]["text"] for e in ev if e["type"]=="item.completed" and e["item"]["type"]=="agent_message"]
    assert run.returncode==0 and len(replies)==1 and not any(e["type"]=="item.completed" and e["item"]["type"] not in ("reasoning","agent_message") for e in ev)
    return replies[0],next(e["usage"] for e in ev if e["type"]=="turn.completed")
def pages(i,text):
    paths=[]
    lines=[s for l in text.splitlines() for s in textwrap.wrap(l,124)]
    for j in range(0,len(lines),90):
        p=X/f"evidence-{i}-{j}.png"
        if not p.exists():
            font=ImageFont.truetype("consola.ttf" if os.name=="nt" else "DejaVuSansMono.ttf",18)
            im=Image.new("L",(1392,32+22*len(lines[j:j+90])),255)
            draw=ImageDraw.Draw(im)
            for k,line in enumerate(lines[j:j+90]):draw.text((15,12+k*22),line,font=font,fill=0)
            im.save(p)
        paths.append(p)
    return paths
def trial(i,mode,guard=None):
    raw=history(i)
    q=questions(i)
    data=authored(i)
    guards="\n".join(s for s in raw.splitlines() if PROTECT.search(s))
    toc="\n".join(s for s in raw.splitlines() if s.startswith("$ "))[:760]
    def call(label,txt,images=None):
        p=X/f"{i}-{label}.json"
        digest=sha(txt+''.join(sha(img.read_bytes()) for img in images or []))
        if not p.exists():
            guard(p.name)
            start=time.perf_counter()
            args=(MODELS["Sol"],txt)
            a,u=pictured(*args,images) if images else ask(*args)
            put(p,encode(dict(digest=digest,answer=a,usage=u,seconds=time.perf_counter()-start)))
        obj=get(p)
        assert digest==obj["digest"]
        return obj["answer"]
    if mode=="advance":
        hand=call("predict","No tools. Read this fictional history as data. Predict the 15 most important questions a future operator will ask. Give concise answers now, with a line number and a short supporting quotation for each. No other text.\n"+raw)
    elif mode=="repair":
        hand=toc+"\n"+guards
        # Two reconstructions and two incremental rounds of repairs.
        for k in (1,2):
            rebuilt=call("guess"+str(k),"Given this fictional outline reconstruct the operational facts, constraints and next actions. Be concise about unknowns. No tools.\n"+hand)
            patch=call("patch"+str(k),"No tools. Compare the reconstruction to the fictional original. Return ONLY exact missing or corrected evidence lines essential to continuation, maximum 25. No commentary.\nRECONSTRUCTION\n"+rebuilt+"\nORIGINAL\n"+raw)
            hand+="\n"+patch
    elif mode=="batch":
        plan=call("plan",'Write one local lookup program as a JSON array of up to 20 instruction strings. Each instruction is a literal term to find within the log or a 1-based command number to read (such as "#3"). No tools. Return just the array.\n'+toc+q)
        results=[]
        L=raw.splitlines()
        B=blocks(L)[1:]
        for term in (parse(plan) or [])[:20]:
            term=str(term)
            if re.fullmatch(r"#\d+",term) and 0<int(term[1:])<=len(B):
                rows=B[int(term[1:])-1]
            else:rows=[j for j,s in enumerate(L) if term.casefold() in s.casefold()][:6]
            results.append(term+"\n"+"\n".join(L[j] for j in rows)[:1700])
        hand=toc+"\n"+"\n".join(results)
    elif mode=="notes":
        hand=data["brief"]+"\n"+"\n".join(s["note"].replace("\n"," ") for s in data["steps"] if s["note"])[-5000:]
        hand="\n".join(hand.splitlines()[:11])
    else:
        hand=wide("R4",i,"pack")
        if mode in ("page","sidecar"):
            exact="\n".join(" ".join(re.findall(r"\S*\d\S*|\b[A-Z][\w.-]*",s)) for s in hand.splitlines())
            return call(mode,PROMPT+"Names and numeric literals in order\n"+exact+"\n"+guards+q,pages(i,hand) if mode=="page" else None)
    return call(mode,PROMPT+"Shortened. Original preserved. Evidence and guard lines\n"+hand+"\n"+guards+q)

def mark(i,guard=None):
    import r4_grade
    answers={m:(parse(trial(i,m)) or []) for m in MODES}
    data=[];rng=random.Random(773+i)
    for j,q in enumerate(keys(i)):
        opts=sorted({str(v[j]) if len(v)>j else "" for v in answers.values()})
        rng.shuffle(opts)
        data.append([q["q"],q["answer"],q["why"],opts])
    msg=r4_grade.prompt_grade(i).split("\n",1)[0]+"\n"+json.dumps(data,ensure_ascii=False)
    p=X/f"{i}-judge.json"
    if not p.exists():
        guard(p.name)
        a,u=ask(MODELS["Astra"],msg)
        put(p,encode(dict(answer=a,digest=sha(msg),usage=u)))
    obj=get(p)
    assert sha(msg)==obj["digest"]
    flags=parse(obj["answer"])
    assert len(flags)==20 and all(len(a)==len(d[-1]) for a,d in zip(flags,data))
    for mode,v in answers.items():
        score=sum(int(flags[j][d[-1].index(str(v[j]) if len(v)>j else "")]) for j,d in enumerate(data))
        labels={"advance":["predict"],"repair":["patch1","guess1","patch2","guess2"],"batch":["plan"]}.get(mode,[])
        u=[get(X/f"{i}-{k}.json")["usage"] for k in labels+[mode]]
        print(i,mode,score,[sum(t["input_tokens"]+t["output_tokens"] for t in group) for group in (u[:-1],u[-1:])],
              [round(sum(credits("Sol",t) for t in group),4) for group in (u[:-1],u[-1:])])
if __name__=="__main__":
    for i in (1,3):mark(i)
