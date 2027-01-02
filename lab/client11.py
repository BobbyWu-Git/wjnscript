from r9_data import *

import os,shutil,tempfile


def call(text,cwd,tid=None,model='gpt-6.3-astra',picture=None):
    env={k:v for k,v in os.environ.items() if k.upper() in "PATH HOME USERPROFILE APPDATA LOCALAPPDATA SYSTEMROOT TEMP TMP TMPDIR COMSPEC PATHEXT LANG CODEX_HOME WINDIR PROGRAMFILES XDG_CONFIG_HOME XDG_RUNTIME_DIR".split()}
    args=[shutil.which("codex.cmd"),"exec","--sandbox","read-only"]
    if tid:args+=["resume"]
    args+=["--ignore-user-config","--skip-git-repo-check","--model",model,"--json","-c","project_doc_max_bytes=0","-c",'model_reasoning_effort="low"',"-c",'web_search="disabled"']
    for opt in ["shell_tool","apps","computer_use","plugins","memories","multi_agent"]:args+=["--disable",opt]
    if picture:args+=["--image",str(Path(picture).resolve())]
    if tid:args+=[tid]
    start=time.perf_counter()
    proc=subprocess.run(args+["-"],cwd=cwd,env=env,input=text.encode(),capture_output=True,timeout=600)
    errors=[];answers=[];u=None;other=[]
    for line in proc.stdout.splitlines():
        ev=json.loads(line)
        if ev["type"]=="thread.started":thread=ev["thread_id"]
        if ev["type"]=="item.completed":
            item=ev["item"]
            if item["type"]=="agent_message":answers.append(item["text"])
            elif item["type"]!="reasoning":other.append(item["type"])
        if ev["type"]=="turn.completed":u=ev["usage"]
        if ev["type"]=="turn.failed":errors.append(str(ev.get("error",{}).get("message",""))[:240])
    if any(re.search("flagged|usage policy|request blocked",x,re.I) for x in errors):raise PermissionError("provider refusal")
    if other:raise PermissionError("unexpected non-text event, withheld: "+str(other))
    if not answers or not u:
        if answers:raise RuntimeError("response without completed usage - inspect")
        raise ConnectionError(str(errors) if errors else "No answer received")
    assert not tid or tid==thread
    return thread,dict(answer=answers,usage=u,seconds=time.perf_counter()-start,prompt=sha(text))



from pathlib import Path
import re
from guard11 import guard
from r11_data import ROOT
def ask(path,text,model="gpt-6.3-astra",picture=None):
    path=Path(path)
    if path.exists():
        r=get(path)
        assert r["prompt"]==sha(text) and r["model"]==model
        return r
    label=str(path.relative_to(ROOT))
    cwd=Path("scratch/round11blank");cwd.mkdir(exist_ok=True)
    for attempt in range(3):
        guard(label)
        try:
            _,r=call(text,str(cwd.resolve()),model=model,picture=picture)
            break
        except ConnectionError as ex:
            print("unanswered",label,str(ex)[:150],flush=True)
            if attempt==2 or re.search("usage limit|quota|safety|policy|credit|blocked",str(ex),re.I):raise
            time.sleep(20)
    if not r['usage']['input_tokens'] or not r['usage']['output_tokens']:guard('ZERO')
    r.update(model=model,effort="low",visual=sha(Path(picture).read_bytes()) if picture else None)
    write(path,r)
    return r
if __name__=="__main__":
    from r11_data import *
    key="Fictional test. No tool. Return exactly 1 if both phrases express the same facts, 0 otherwise. Two envelopes arrived. / Three envelopes arrived."
    x=ask(ROOT/"floor/grade-smoke.json",key,"gpt-6-luna")
    print(x["answer"],x["usage"])
