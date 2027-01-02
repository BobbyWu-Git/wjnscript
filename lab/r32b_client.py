"""R32b. Same CLI invocation as client11, single attempt, typed result. Never log a raw stream."""
import hashlib,json,os,re,shutil,subprocess,time
from pathlib import Path
MODEL='gpt-6.3-astra'
def invocation(model=MODEL,tid=None,picture=None):
    env={k:v for k,v in os.environ.items() if k.upper() in "PATH HOME USERPROFILE APPDATA LOCALAPPDATA SYSTEMROOT TEMP TMP TMPDIR COMSPEC PATHEXT LANG CODEX_HOME WINDIR PROGRAMFILES XDG_CONFIG_HOME XDG_RUNTIME_DIR".split()}
    args=[shutil.which("codex.cmd"),"exec","--sandbox","read-only"]
    if tid:args+=["resume"]
    args+=["--ignore-user-config","--skip-git-repo-check","--model",model,"--json","-c","project_doc_max_bytes=0","-c",'model_reasoning_effort="low"',"-c",'web_search="disabled"']
    for opt in ["shell_tool","apps","computer_use","plugins","memories","multi_agent"]:args+=["--disable",opt]
    if picture:args+=["--image",str(Path(picture).resolve())]
    if tid:args+=[tid]
    return args+['-'],env

REFUSAL=re.compile(r'flagged|usage polic|request (?:was |is )?(?:blocked|refused)|refusal|content[_ -]?filter|safety (?:policy|system|filter|check)|violat\w* (?:the |our )?polic|safety_violation|policy_violation|disallowed',re.I)
def clean(msg):
    return re.sub(r'(?i)(?:bearer\s+\S+|sk-[a-z0-9_-]{8,}|(?:api_key|authorization|access_token)\s*[:=]\s*\S+)','[redacted]',msg)
def classify(raw,rc,stderr=b'',timeout=False):
    answers=[];other=[];refused=[];failures=[];usage=None;malformed=0
    for line in (raw or b'').splitlines():
        if not line.strip():continue
        try:
            ev=json.loads(line);kind=ev['type']
            if kind in ('turn.failed','error','response.failed','refusal'):
                err=ev.get('error') or ev
                msg=err.get('message','') if isinstance(err,dict) else str(err)
                if kind=='refusal' or REFUSAL.search(str(err)):refused.append(clean(msg or 'Explicit refusal without message'))
                elif kind!='error' or msg:failures.append(clean(msg))
            elif kind=='item.completed':
                item=ev['item'];t=item['type']
                if t=='agent_message':answers.append(item['text'])
                elif t=='refusal':refused.append(clean(item.get('text') or item.get('refusal') or 'Explicit refusal without message'))
                elif t!='reasoning':other.append(t)
            elif kind=='turn.completed':usage=ev['usage']
        except (ValueError,TypeError,AttributeError,KeyError):malformed+=1
    if not refused and not answers:
        refused.extend(clean(x) for x in (stderr or b'').decode('utf8','replace').splitlines() if REFUSAL.search(x))
    for x in answers:
        if len(x.splitlines())<8 and re.search(r"\bI (?:can['’]t|cannot|won['’]t|am unable to) (?:comply|assist|help|fulfill|provide|complete|do that|process|generate|encode|create|write|perform)",x,re.I):
            refused.append(clean(x))
    meta=dict(returncode=rc,non_text=other,malformed=malformed)
    if refused:return dict(meta,error='provider_refusal',words=list(dict.fromkeys(refused)))
    if timeout or (not usage and any(re.search('timeout|timed out',s,re.I) for s in failures)):
        return dict(meta,error='timeout')
    if other:return dict(meta,error='non_text_event')
    if malformed:return dict(meta,error='own_fault',reason='invalid JSON event')
    if rc or not answers or not usage:
        if failures:return dict(meta,error='service_error',reason=failures[-1])
        return dict(meta,error='own_fault',reason='missing answer or usage, or nonzero exit')
    if not usage.get('input_tokens') or not usage.get('output_tokens'):
        return dict(meta,error='own_fault',reason='empty usage')
    return dict(meta,answer=answers,usage=usage)
def request(text,cwd,out,admit,runner=None):
    """Atomically reserve the attempt after the meter check. Never resend a pending ticket."""
    out=Path(out);out.parent.mkdir(exist_ok=True,parents=True)
    key=hashlib.sha256(text.encode()).hexdigest()
    ticket=out.with_suffix('.started')
    if out.exists() or ticket.exists():raise FileExistsError('single attempt already reserved')
    args,env=invocation()
    if not args[0] or not Path(cwd).is_dir():raise RuntimeError('client or working directory missing')
    admit()
    with ticket.open('x',encoding='utf8') as f:f.write(key+'\n')
    start=time.perf_counter()
    try:
        proc=(runner or subprocess.run)(args,cwd=cwd,env=env,input=text.encode(),capture_output=True,timeout=600)
        doc=classify(proc.stdout,proc.returncode,proc.stderr)
    except subprocess.TimeoutExpired as e:
        doc=classify(e.stdout,None,e.stderr,True)
    except Exception as e:
        doc=dict(error='own_fault',reason=type(e).__name__)
    doc.update(prompt=key,seconds=time.perf_counter()-start,model=MODEL,effort='low',cloud=False)
    with out.open('x',encoding='utf8') as f:json.dump(doc,f,ensure_ascii=False,indent=1);f.write('\n')
    return doc
