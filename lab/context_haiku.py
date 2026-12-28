"""Optional subscription reader. Caller sets a separate limit before online use."""
from pathlib import Path
import os,json,tempfile,subprocess
def call(prompt):
    cap=int(os.environ.get("WJN_HAIKU_LIMIT","0"))
    if not 0<cap<=100:raise RuntimeError("Set a context-study call allowance in WJN_HAIKU_LIMIT")
    d=Path("scratch/context-haiku")
    d.mkdir(parents=True,exist_ok=True)
    for n in range(1,cap+1):
        try:(d/str(n)).touch(exist_ok=False);break
        except FileExistsError:pass
    else:raise RuntimeError("Call allowance reached")
    keys="PATH HOME USERPROFILE LOCALAPPDATA APPDATA SYSTEMROOT TEMP TMP TMPDIR COMSPEC PATHEXT LANG WINDIR PROGRAMFILES".split()
    with tempfile.TemporaryDirectory() as folder:
        p=subprocess.run(["claude","-p","--model","claude-haiku-5-5","--safe-mode","--no-session-persistence","--tools","","--strict-mcp-config","--disable-slash-commands","--output-format","json"],cwd=folder,input=prompt.encode(),capture_output=True,env={k:v for k,v in os.environ.items() if k.upper() in keys},timeout=300)
    if p.returncode:raise RuntimeError("Claude did not complete")
    obj=json.loads(p.stdout)
    models=list(obj["modelUsage"])
    if len(models)!=1 or not models[0].startswith("claude-haiku-5-5") or obj.get("is_error") or obj["num_turns"]!=1:raise RuntimeError("unconfirmed model or incomplete answer")
    usage={k:int(obj["usage"].get(k,0)) for k in ("input_tokens","cache_creation_input_tokens","cache_read_input_tokens","output_tokens")}
    usage["reported_model"]=models[0]
    return obj["result"],usage
