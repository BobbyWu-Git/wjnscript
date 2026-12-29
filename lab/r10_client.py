from r9_data import *

import os,shutil,tempfile


def call(text,cwd,tid=None):
    env={k:v for k,v in os.environ.items() if k.upper() in "PATH HOME USERPROFILE APPDATA LOCALAPPDATA SYSTEMROOT TEMP TMP TMPDIR COMSPEC PATHEXT LANG CODEX_HOME WINDIR PROGRAMFILES XDG_CONFIG_HOME XDG_RUNTIME_DIR".split()}
    args=[shutil.which("codex.cmd"),"exec","--sandbox","read-only"]
    if tid:args+=["resume"]
    args+=["--ignore-user-config","--skip-git-repo-check","--model","gpt-6.3-astra","--json","-c","project_doc_max_bytes=0","-c",'model_reasoning_effort="low"',"-c",'web_search="disabled"']
    for opt in ["shell_tool","apps","computer_use","plugins","memories","multi_agent"]:args+=["--disable",opt]
    if tid:args+=[tid]
    start=time.perf_counter()
    proc=subprocess.run(args+["-"],cwd=cwd,env=env,input=text.encode(),capture_output=True,timeout=480)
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


MODEL="gpt-6.3-astra"
ROOT=Path("round10")
def validate(doc,prior):
    u=doc["usage"]
    if not u or not u["input_tokens"] or not u["output_tokens"]:
        raise RuntimeError("STOP: no reported usage")
    assert 0<=u["cached_input_tokens"]<=u["input_tokens"]
    assert u["cache_write_input_tokens"]==0
    if prior is not None:
        assert doc["cumulative"]=={k:v+prior[k] for k,v in u.items()}
    assert doc["model"]==MODEL and doc["effort"]=="low"

class Client:
    def __init__(self,stage,i,arm,guard=None):
        self.dir=ROOT/stage/"runs"/f"{i:02}-{arm}"
        self.name=f"{stage}/{i}/{arm}"
        self.guard=guard
        self.turns=[]
        self.last={}
    def ask(self,role,tag,body,prefix="",incoming=""):
        prior=self.last.get(role)
        if prior:prefix=""
        msg=body+incoming
        path=self.dir/(tag+".json")
        if not path.exists():
            if self.guard is None:raise FileNotFoundError(path)
            ptr=Path("scratch/threads10")/self.dir/(role+".json")
            ptr.parent.mkdir(parents=True,exist_ok=True)
            work=ptr.parent/role if self.name.startswith('practice/') else Path('scratch/blank10')
            work.mkdir(exist_ok=True)
            tid=get(ptr)["thread"] if prior else None
            self.guard(self.name+"/"+tag)
            thread,d=call(prefix+msg,str(work.resolve()),tid)
            if not prior:write(ptr,dict(thread=thread))
            u=d["usage"]
            if not u or not u.get("input_tokens") or not u.get("output_tokens"):
                self.guard("ZERO")
                raise RuntimeError("STOP: zero usage")
            if prior:
                d["cumulative"]=u
                d["usage"]={k:v-prior[k] for k,v in u.items()}
                if d["usage"]["input_tokens"]<=0 or d["usage"]["output_tokens"]<=0:
                    self.guard("ZERO")
                    raise RuntimeError("STOP: zero incremental usage")
            write(path,dict(**d,model=MODEL,effort="low",role=role,body=sha(msg),style=sha(prefix)))
        x=get(path)
        validate(x,prior)
        assert x["body"]==sha(msg) and x["role"]==role
        if prefix is not None:assert x["prompt"]==sha(prefix+msg) and x["style"]==sha(prefix)
        self.last[role]=x.get("cumulative",x["usage"])
        self.turns.append(dict(tag=tag,raw=x,incoming=incoming,body=msg,style=prefix,wire=""))
        return x["answer"][-1].strip()
