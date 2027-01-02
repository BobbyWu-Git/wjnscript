"""One Codex run at a time, no tools, empty folder. Each prompt is sent once; a refusal ends the test."""
import json,sys,os,re,shutil,subprocess,time,hashlib,datetime
from pathlib import Path
sys.path.insert(0,'scratch')
from meter4 import read as meter
from guard11 import available
D=Path('round17/test').resolve();R=D/'runs';FZ=json.loads((D/'freeze.json').read_bytes())
BLANK=Path('scratch/round17blank').resolve()
OFF='shell_tool apps computer_use browser_use browser_use_external browser_use_full_cdp_access in_app_browser in_app_chat in_app_local_automation plugins remote_plugin memories multi_agent goals image_generation hooks fast_mode model_catalog_in_context model_catalog_lookup code_mode_host'.split()
KEEP="PATH HOME USERPROFILE APPDATA LOCALAPPDATA SYSTEMROOT TEMP TMP COMSPEC PATHEXT CODEX_HOME WINDIR PROGRAMFILES".split()
HOLD={'write-helped'}
def price(u):return ((u['input_tokens']-u['cached_input_tokens'])*200+u['cached_input_tokens']*10+u['output_tokens']*1000)/1e6
def spent():return sum(price(json.JSONDecoder().raw_decode(p.read_text(encoding='utf8'))[0]['usage']) for p in [*R.glob('*.json'),*R.glob('*.failed')] if json.JSONDecoder().raw_decode(p.read_text(encoding='utf8'))[0]['usage'])
def used_model(thread):
    day=Path(os.environ['USERPROFILE'])/'.codex'/'sessions'
    now=datetime.date.today();hits=[p for d in (now,now-datetime.timedelta(1)) for p in (day/f'{d:%Y}'/f'{d:%m}'/f'{d:%d}').glob(f'*{thread}*.jsonl')]
    seen=set()
    for p in hits:
        for l in p.open(encoding='utf8'):
            o=json.loads(l)
            if o.get('type')=='turn_context':c=o['payload'];seen.add((c.get('model'),str(c.get('effort')),str(c.get('service_tier'))))
    return sorted(seen)
def one(name,text,ceiling):
    out=R/(name+'.json')
    if out.exists():return
    now=datetime.datetime.now().time()
    if datetime.time(7,11)<=now<datetime.time(7,50):raise SystemExit('quiet window 7:15 to 7:50')
    while available()<2.5:
        if datetime.time(7,11)<=datetime.datetime.now().time()<datetime.time(7,50):raise SystemExit('quiet window')
        time.sleep(5)
    if spent()>=ceiling:raise SystemExit('ceiling reached')
    BLANK.mkdir(exist_ok=True);assert not any(BLANK.iterdir())
    args=[shutil.which('codex.cmd'),'exec','--sandbox','read-only','--ignore-user-config','--ignore-rules','--skip-git-repo-check','--no-subagents','--model',FZ['model'],'--json','-c','project_doc_max_bytes=0','-c',f'model_reasoning_effort="{FZ["effort"]}"','-c','web_search="disabled"']
    for x in OFF:args+=['--disable',x]
    env={k:v for k,v in os.environ.items() if k.upper() in KEEP}
    t=time.perf_counter();proc=subprocess.Popen(args+['-'],cwd=BLANK,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW|subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    proc.stdin.write(text.encode());proc.stdin.close();got=[]
    for l in proc.stdout:
        got.append(l)
        if re.search(rb'blocked|usage policy|flagged',l,re.I) and b'"type":"error"' in l.replace(b' ',b''):
            # Our own process tree only: the client would otherwise send the blocked request again.
            subprocess.run(['taskkill','/PID',str(proc.pid),'/T','/F'],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW);break
    proc.wait(timeout=60);p=type('P',(),dict(stdout=b''.join(got),stderr=b''))
    took=time.perf_counter()-t;ans=[];u=None;other=[];err=[];thread=None
    for l in p.stdout.splitlines():
        if not l.startswith(b'{'):continue
        e=json.loads(l)
        if e['type']=='thread.started':thread=e['thread_id']
        if e['type']=='item.completed':
            i=e['item'];(ans.append(i['text']) if i['type']=='agent_message' else None if i['type']=='reasoning' else other.append(i['type']+' '+str(i.get('message',''))[:160]))
        if e['type']=='turn.completed':u=e['usage']
        if e['type'] in('turn.failed','error'):err.append(json.dumps(e)[:300])
    rec=dict(name=name,prompt=hashlib.sha256(text.encode()).hexdigest(),usage=u,answer=ans,other=other,errors=err,seconds=round(took,1),clock=datetime.datetime.now().isoformat(timespec='seconds'),cli='0.180.0',ran_as=used_model(thread) if thread else [])
    if not u or not ans or err:
        (R/(name+'.failed')).write_text(json.dumps(rec,indent=1)+p.stderr.decode(errors='replace')[-600:],encoding='utf8');raise SystemExit(f'STOP {name}: {err or p.stderr.decode(errors="replace")[-400:]}')
    out.write_bytes((json.dumps(rec,ensure_ascii=False,indent=1)+'\n').encode())
    print(name,{k:v for k,v in u.items()},rec['seconds'],'s',round(price(u),2),'credits',rec['ran_as'],other,flush=True)
if __name__=='__main__':
    R.mkdir(exist_ok=True)
    if sys.argv[1]=='tiny':one('tiny',(D/'prompt-tiny.txt').read_text(encoding='utf8'),1e9);print(json.loads((R/'tiny.json').read_bytes())['answer'],meter())
    else:
        lim=float(sys.argv[2]);end=time.time()+float(sys.argv[3])
        for n in FZ['order']:
            if (R/(n+'.json')).exists() or (R/(n+'.failed')).exists():continue
            if n.rsplit('-',1)[0] in HOLD:print('held, was blocked once:',n);continue
            if time.time()>end:break
            text=(D/f'prompt-{n.rsplit("-",1)[0]}.txt').read_bytes().decode()
            assert hashlib.sha256(text.encode()).hexdigest()==FZ['prompts'][n.rsplit('-',1)[0]]
            one(n,text,lim)
        print('spent',round(spent(),1),'done',len(list(R.glob('*-?.json'))),meter())
