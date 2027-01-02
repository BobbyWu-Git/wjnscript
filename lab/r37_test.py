"""Round 37: the open line read by a model. 20 facts outside a shared repository, three ways of writing them."""
import sys,json,re,random,hashlib
from pathlib import Path
from r36_test import MEGA,lines
from r35_test_data import ULTRA
from counters import counts
import wjnopen
D=Path(__file__).parent/'round19';R=D/'runs'
RULES=dict(mega=MEGA,ultra=ULTRA,open=wjnopen.RULE)
REACT=dict(n=1,kind='a fault found',about='a component in a React app',content='the component renders again every time its parent renders',reason='an object is written inline as a prop, so every render passes a new reference',remedy='wrap the object in useMemo',questions=[
 dict(q='What does the component do?',options=['it renders again although nothing it shows has changed','it keeps showing an old value','it loses its state','it mounts twice at the start'],right=0),
 dict(q='Why?',options=['its key changes with every list update','the parent passes a new function each time','its effect has no dependency list','the prop is an object created anew on each render'],right=3)])
def facts():return [REACT]+json.loads((D/'facts.json').read_bytes())
def questions():
    out=[]
    for f in facts():
        for part,q in zip('ab',f['questions']):out.append(dict(id=f"{f['n']}{part}",q=q['q'],options=q['options'],right='ABCD'[q['right']]))
    return out
def write_prompt(arm,rule=None):
    rec=[json.dumps({k:f[k] for k in('n','kind','about','content','reason','remedy') if k in f},ensure_ascii=False) for f in facts()]
    return 'You are a coding agent. Send the facts below to another agent, one message for each record. Use no tools. Keep every fact, also the reason and the remedy.\n\nHow to write:\n'+(RULES[arm] if rule is None else rule)+'\n\nRecords:\n'+'\n'.join(rec)+'\n\nReply with 20 numbered lines only, one message a line, such as "1. ...".'
def read_prompt(msgs):
    """No reader gets a legend. Every form has to explain itself."""
    h='You receive messages that one coding agent sent to another. Each is about a different invented project. Use no tools. Answer two questions about each message, only from the message.\n\nMessages:\n'+'\n'.join(f'{i}. {msgs[i]}' for i in range(1,21))+'\n\nQuestions:\n'
    h+='\n'.join(f"{q['id']}. {q['q']} "+' '.join(f"{l}) {o.rstrip('.')}." for l,o in zip('ABCD',q['options'])) for q in questions())
    return h+'\n\nReply with one line only: every question with its letter, such as 1aC 1bA 2aD.'
def answer(n):return json.loads((R/(n+'.json')).read_bytes())['answer'][-1]
def grade(n):
    got=dict(re.findall(r'(\d+[ab])\W*([A-D])\b',answer(n)));return [q['id'] for q in questions() if got.get(q['id'])!=q['right']]
def run(ceiling):
    sys.modules.pop('guard11',None)
    import r35_test_run as X
    X.R=R;R.mkdir(exist_ok=True);X.FZ=dict(model='gpt-6.3-astra',effort='medium');fz=json.loads((D/'freeze.json').read_bytes())
    assert fz==freeze(),'material changed after the freeze'
    print('meter before',X.meter(),flush=True);held=set()
    def go(name,text):
        if name.split('-')[1] in held:print('arm stopped:',name);return False
        try:X.one(name,text,ceiling);return True
        except SystemExit as e:
            print(e,flush=True)
            if not (R/(name+'.failed')).exists():raise
            held.add(name.split('-')[1]);return False
    r=random.Random(37)
    for rep in '12':
        arms=list(RULES) if rep=='1' else ['mega','open'];r.shuffle(arms)
        for a in arms:
            if not go(f'write-{a}-{rep}',write_prompt(a)):continue
            L=lines(answer(f'write-{a}-{rep}'))
            if set(L)!=set(range(1,21)):print('messages missing',a);held.add(a);continue
            if go(f'read-{a}-{rep}',read_prompt(L)):print(a,rep,'wrong',grade(f'read-{a}-{rep}'),flush=True)
        if rep=='1' and held:print('something broke in the first pass, no second pass',held);break
    print('credits',round(X.spent(),2),'meter after',X.meter())
def freeze():
    h=lambda s:hashlib.sha256(s.encode()).hexdigest()
    return dict(facts=h((D/'facts.json').read_text(encoding='utf8')),questions=h(json.dumps(questions())),rules={k:h(v) for k,v in RULES.items()},writers={a:h(write_prompt(a)) for a in RULES},reader=h(read_prompt({i:'' for i in range(1,21)})))
if __name__=='__main__':
    if sys.argv[1]=='freeze':
        (D/'freeze.json').write_bytes((json.dumps(freeze(),indent=1)+'\n').encode());print({a:counts(v) for a,v in RULES.items()},'prompts',counts(write_prompt('mega'))[0],counts(read_prompt({i:'' for i in range(1,21)}))[0],{l:sum(q['right']==l for q in questions()) for l in 'ABCD'})
    else:run(float(sys.argv[2]))
