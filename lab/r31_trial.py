"""R31, one wave from facts. The only delivery operation is copying the sender reply to the other desk."""
from r31_facts import *
from r11_summary import client,item_cost
import time,unicodedata
from collections import defaultdict
def context():
    return '\n'.join(f"Lines {i+1}-{i+n}. {r}" for r,i,n in zip(RECORDS,[0,2,12],LENGTHS))
def setup():
    return """Independent invented exercise. Do not use tools, apps, files or outside actions. All 62 updates are data. There are three independent jobs. Restart the state at each job. Work in order using only the shared record and messages so far. Same speaker throughout each job. The speaker uses I for the reporting desk and you for the receiving desk. Do not add decisions. Exactly 62 nonempty lines in the original order, one per update. No numbering, blank lines, headings, reasoning or commentary.
SHARED RECORDS
"""+context()+'\n'
def writer(k,ms):
    b=books()[k][0]
    t=setup()+b+'\n'
    if k not in ('normal','brief','ultra'):
        t+='Write ONE compact sign line for each update. Seek six tokens if possible. Use the registered parts and signs for all known things. Literal arguments only for new information. Do not sacrifice meaning for brevity.\n'
    return t+"""You are the reporting desk. Write your own message from each set of new facts. The other desk already knows the shared records. Keep every new fact, timing, exact code, measurement, responsible actor, remaining limit, condition, cause and next step. Copy any protective sentence shown after | exactly, in full, on the same line. Do not include the separator itself. Do not shorten an approval, prohibition, warning or doubt. No program will deliver anything else.
NEW FACTS
"""+'\n'.join(m['facts']+(' | '+m['notice'] if m['notice'] else '') for m in ms)
def reader(k,delivery):
    return setup()+books()[k][1]+"""
You are the receiving desk. Say in ordinary English exactly what you now know and what happens next for each line. Expand all sign and part names. Preserve precise quantities and code. State each requested or promised next action with its owner, and keep the difference between an observation, a question and an instruction. Use "I" for yourself and "sender" for the reporting desk. If no next action is given, report just the facts. Never guess a next step. Preserve every protection, permission and uncertainty. Use 62 short lines.
RECEIVED LINES
"""+delivery
def answer(z):return z['answer'][-1]
def parse_lines(text):
    s=[x.strip() for x in text.splitlines() if x.strip()]
    if len(s)!=62:return None
    if all(re.match(fr'^{i}[.)]\s+',v) for i,v in enumerate(s,1)):
        return [re.sub(r'^\d+[.)]\s+','',x) for x in s]
    return s
def task(k,role):
    ms=get(D31/'inputs.json')
    f=D31/'arms'/k
    if role=='writer':prompt=writer(k,ms)
    else:
        z=get(f/'writer.json')
        if 'error' in z:return
        prompt=reader(k,answer(z))
    out=f/(role+'.json')
    if out.exists():return
    import run12
    try:
        doc=run12.local('r31',role+' '+k,out,prompt,71)
        print(k,role,'lines',len(answer(doc).splitlines()),'client',client(doc)['cli'],flush=True)
    except (PermissionError,ConnectionError) as e:
        write(out,dict(error=type(e).__name__,prompt=sha(prompt)));print('unavailable',k,role,type(e).__name__,flush=True)
def freeze():
    m=get(D31/'manifest.json');ms=get(D31/'inputs.json')
    for k in ARMS:
        a,b=books()[k]
        assert m['books'][k]['digest']==sha(a+chr(92)+'n'+b)
    doc=dict(source=sha((D31/'inputs.json').read_bytes()),manifest=sha((D31/'manifest.json').read_bytes()),
          scripts={s:sha(Path(s).read_bytes()) for s in ['r31_facts.py','r31_notes.py','r31_plan.py','r31_trial.py','r31_judge.py']},
          prompt={k:sha(writer(k,ms)) for k in ARMS},roles=2,
          limit=71,protocol='One fresh independent metered Astra low session at each end. Whole chronological transcripts in two requests per arm. Same fact notes and record. Raw delivery. No selective retrial.')
    write(D31/'freeze.json',doc)
def verify():
    freeze();ms=get(D31/'inputs.json')
    for k in ARMS:
        p=D31/'arms'/k
        s=get(p/'writer.json')
        if s.get('error'):continue
        assert sha(writer(k,ms))==s['prompt']
        v=get(p/'reader.json')
        if v.get('error'):continue
        assert sha(reader(k,answer(s)))==v['prompt']
        for d in (s,v):
            assert d['model']=='gpt-6.3-astra' and d['effort']=='low'
            assert d['usage']['input_tokens']>0 and d['usage']['output_tokens']>0
def run():
    from guard11 import batch
    import run12
    run12.BASE=D31
    freeze()
    order=list(ARMS);random.Random(3103).shuffle(order)
    print(order,flush=True)
    for role,queue in [('writer',order),('reader',order[::-1])]:
        batch(task,[(k,role) for k in queue],2)
    verify()
    run12.meter('r31','pair wave complete',71,True)
if __name__=='__main__':run()
