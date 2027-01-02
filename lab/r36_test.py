"""Round 36: two megacave arms on the 60 messages, questions and prompts of round 35. Prompts, runs, score."""
import sys,json,hashlib,random,re
from pathlib import Path
import r35_test_data as T
from r35_test_data import deck,ix,nm,NAMES,STAMP,facts,questions,attach
from counters import counts
D=Path(__file__).parent/'round18';R=D/'runs'
# Our own short wording of Caveman 5.1.0's classical Chinese mode, as round 35 did for ultra. Its text is not copied here.
MEGA='Megacave: write Classical Chinese (文言文), not modern Chinese. Verb before object, drop recoverable subjects, one particle instead of a connective phrase. State each fact once. Code, paths, function names, error texts and numbers exact, in original script. Never drop a negation. Two readings possible: modern Chinese.'
WRITE=dict(mega=MEGA+' Name the commit.',megahelp=MEGA+' '+NAMES+' Example of a test case: split_tag nested.'+STAMP)
READ=dict(mega='',megahelp=NAMES)
SKILL=Path(__file__).parent/'scratch/megacave/skills_megacave_SKILL.md'
def write_prompt(arm,n=60,rule=None):
    return 'You are a coding agent. Send the facts below to another agent, one message for each record. Use no tools. Keep every fact. Where a record has "add word for word", end the message with that text unchanged.\n\nHow to write:\n'+(WRITE[arm] if rule is None else rule)+'\n\nRecords:\n'+'\n'.join(facts()[:n])+f'\n\nReply with {n} numbered lines only, one message a line, such as "1. ...".'
def read_prompt(rule,msgs,n=60):
    h='You receive messages that one coding agent sent to another about a small invented Python project. Use no tools. Answer one question about each message.\n\n'
    h+=('How the messages are written:\n'+rule+'\n\n') if rule else ''
    h+='Messages:\n'+'\n'.join(f'{i}. {msgs[i]}' for i in range(1,n+1))+'\n\n'
    if n==60:h+='\n\n'.join(attach())+'\n\n'
    h+='Questions. A test case is named by its function and its case.\n'+'\n'.join(f"{q['number']}. {q['q']} "+' '.join(f'{l}) {o}.' for l,o in zip('ABCD',q['options'])) for q in questions()[:n])
    return h+'\n\nReply with one line only: every number with its letter, such as 1A 2B 3C.'
def lines(a):
    got={}
    for l in a.splitlines():
        m=re.match(r'\s*(\d+)[.)、．]\s*(.*\S)',l)
        if m:got[int(m[1])]=m[2]
    return got
def answer(name,d=R):return json.loads((d/(name+'.json')).read_bytes())['answer'][-1]
def same_as_35():
    """The two builders give round 35's frozen prompts byte for byte when fed round 35's material."""
    fz=json.loads((T.D/'freeze.json').read_bytes())['prompts'];h=lambda s:hashlib.sha256(s.encode()).hexdigest()
    for f,k in T.FORMS.items():
        assert h(read_prompt(T.READ[f],{p['number']:p[k] for p in T.P}))==fz['read-'+f] and h(write_prompt(f,rule=T.WRITE[f]))==fz['write-'+f],f
    return True
def run(stage,ceiling):
    sys.modules.pop('guard11',None)  # r35_test_data puts a stub there
    import r35_test_run as X
    X.R=R;R.mkdir(exist_ok=True);X.FZ=dict(model='gpt-6.3-astra',effort='medium')
    print('meter before',X.meter(),flush=True);held={p.name.split('-')[1] for p in R.glob('*.failed')}
    def go(name,text):
        arm=name.split('-')[1]
        if arm in held:print('arm stopped:',name);return
        try:X.one(name,text,ceiling)
        except SystemExit as e:
            print(e,flush=True)
            if (R/(name+'.failed')).exists():held.add(arm)
            else:raise
    if stage=='trial':
        for a in WRITE:
            go(f'write-{a}-t',write_prompt(a,10))
            if (R/f'write-{a}-t.json').exists():go(f'read-{a}-t',read_prompt(READ[a],lines(answer(f'write-{a}-t')),10))
    elif stage=='full':
        r=random.Random(36)
        for rep in '123':
            arms=list(WRITE);r.shuffle(arms)
            for a in arms:
                go(f'write-{a}-{rep}',write_prompt(a))
                if a not in held:
                    L=lines(answer(f'write-{a}-{rep}'))
                    if set(L)!=set(range(1,61)):print('messages missing, arm stopped',a,sorted(set(range(1,61))-set(L)));held.add(a);continue
                    go(f'read-{a}-{rep}',read_prompt(READ[a],L))
    elif stage=='skill':go('write-skill-1',write_prompt('mega',rule=SKILL.read_text(encoding='utf8')+'\n\nName the commit.'))
    print('credits',round(X.spent(),2),'meter after',X.meter())
def grade(name,n):
    got=dict((int(a),b) for a,b in re.findall(r'(\d+)\s*([A-D])\b',answer(name)));return [q['number'] for q in questions()[:n] if got.get(q['number'])!=q['right']]
if __name__=='__main__':
    assert same_as_35()
    if sys.argv[1]=='check':print('round 35 prompts rebuilt byte for byte');print({a:(counts(WRITE[a]),counts(READ[a])) for a in WRITE},'ultra',counts(T.WRITE['ultra']),'whole skill',counts(SKILL.read_text(encoding='utf8')))
    else:run(sys.argv[1],float(sys.argv[2]))
