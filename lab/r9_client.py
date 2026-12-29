from r9_data import *

import os,shutil,tempfile


def call(text,cwd,tid=None):
    env={k:v for k,v in os.environ.items() if k.upper() in "PATH HOME USERPROFILE APPDATA LOCALAPPDATA SYSTEMROOT TEMP TMP TMPDIR COMSPEC PATHEXT LANG CODEX_HOME WINDIR PROGRAMFILES XDG_CONFIG_HOME XDG_RUNTIME_DIR".split()}
    args=[shutil.which("codex.cmd"),"exec","--sandbox","read-only"]
    if tid:args+=["resume"]
    args+=["--ignore-user-config","--skip-git-repo-check","--model","gpt-6.2-sol","--json","-c","project_doc_max_bytes=0","-c",'model_reasoning_effort="low"',"-c",'web_search="disabled"']
    for opt in ["shell_tool","apps","computer_use","plugins","memories","multi_agent"]:args+=["--disable",opt]
    if tid:args+=[tid]
    start=time.perf_counter()
    proc=subprocess.run(args+["-"],cwd=cwd,env=env,input=text.encode(),capture_output=True,timeout=240)
    if proc.returncode:raise RuntimeError(proc.stderr.decode(errors="replace")[-320:])
    answers=[]
    for line in proc.stdout.splitlines():
        ev=json.loads(line)
        if ev["type"]=="thread.started":thread=ev["thread_id"]
        if ev["type"]=="item.completed":
            item=ev["item"]
            if item["type"]=="agent_message":answers.append(item["text"])
            else:assert item["type"]=="reasoning"
        if ev["type"]=="turn.completed":u=ev["usage"]
    assert not tid or tid==thread
    return thread,dict(answer=answers,usage=u,seconds=time.perf_counter()-start,prompt=sha(text))

def infer(tag,role,text,twice,loc,guard):
    # A second call in the same role stays on the original thread. Session pointers never enter the corpus.
    path=Path("scratch")/"resume9"/loc.parent.parent.name/loc.name/(role+".json")
    path.parent.mkdir(parents=True,exist_ok=True)
    directory=path.parent/role
    directory.mkdir(exist_ok=True)
    old=get(path) if twice else {}
    guard(tag)
    tid,d=call(text,str(directory.resolve()),old.get("tid"))
    if not twice:
        write(path,dict(tid=tid,usage=d["usage"]))
    else:
        d["cumulative"]=d["usage"]
        d["usage"]={k:v-old["usage"][k] for k,v in d["usage"].items()}
        assert all(v>=0 for v in d["usage"].values())
    d["pre"]=d["answer"][:-1]
    d["answer"]=d["answer"][-1]
    return d
