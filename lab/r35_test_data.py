"""Frozen material of the small real test: prompts, one question per message, right answers. No model here."""
import json,random,hashlib,sys,types
from pathlib import Path
sys.modules.setdefault('guard11',types.SimpleNamespace(wait_room=lambda:None))
from r35_bench import deck,ix,nm,NAMES,EXAMPLES
from r34_codec import LET,git
from r34_fixture import ROOT,D as D16
from r35_codec import digest,change
D=Path(__file__).parent/'round17'/'test'
P=json.loads((D.parent/'pairs.json').read_bytes())
FORMS=dict(normal='normal',ultra='ultra',helped='ultra_same',wjn='seen')
F=[nm.of[k] for k in LET];FILES=[nm.of[k] for k in 'abcde']
def case(t):f,c=nm.case[t];return f'{nm.of[f]} {c}'
def fails(gs):
    return '; '.join(nm.of[f]+': '+', '.join(nm.case[t][1] for t in fs) for f,fs in gs if fs) or 'none'
NOTICE={4:('What is the writer unsure about?','whether the tag value can contain another equals sign',['whether the case passes on Windows','whether clean_label is correct','nothing, the writer is sure']),
 6:('What must not be changed?','whitespace inside a label',['outer whitespace of a label','the order of labels','nothing is forbidden']),
 23:('What was not tested?','daylight saving transitions',['leap years','negative hours','everything was tested']),
 31:('What is the writer unsure about?','whether zero ever represents missing data',['whether negative levels are valid','whether 50 is the right default','nothing, the writer is sure']),
 47:('What was not tested?','the command-line interface',['the order of labels','the export','everything was tested']),
 52:('What is forbidden?','publishing the export',['changing count_pages','running the tests','nothing is forbidden']),
 60:('What may the receiver do?','review, but neither merge nor publish',['review and merge','review, merge and publish','publish after the review'])}
def questions():
    r=random.Random(3512);out=[]
    for i,(k,rev,s,why,n) in enumerate(deck,1):
        def pick(right,pool,m=3):return right,r.sample([x for x in pool if x!=right],m)
        if i in NOTICE:q,a,bad=NOTICE[i]
        elif k=='order':
            q='What must be run?'
            if s=='*':a,bad='the whole suite',['only the count_pages tests','only the clean and clock files','nothing, it reports a result']
            elif s[0].isdigit():
                f=nm.case[s.split(',')[0]][0];cs=[case(t) for t in s.split(',')];al=[case(t) for t in ix.ids(f)]
                a=' and '.join(cs);bad=[al[0]+' and '+al[1] if cs!=al[:2] else al[0]+' and '+al[2],'all tests of '+nm.of[f],'only '+cs[0]]
            else:
                what='file' if s[0].islower() else 'function';pool=FILES if s[0].islower() else F;me=[nm.of[x] for x in s]
                show=lambda v:'all tests of the '+what+(' ' if len(v)==1 else 's ')+' and '.join(v);a=show(me)
                o=[x for x in pool if x not in me];r.shuffle(o);bad=[show([me[0],o[0]]),show([o[1]]),'nothing, it reports a result']
        elif k=='test':
            q='Which cases failed?';gs=ix.testrows(s);a=fails(gs);fs=[f for f,_ in gs][:2] if s[0]!='*' else ['A','J'];o=[]
            while len(o)<3:
                g=[(f,[t for t in ix.ids(f) if r.random()<.45]) for f in fs];x=fails(g)
                if x!=a and x not in o:o.append(x)
            bad=o if a=='none' else o[:2]+['none'] if 'none' not in o else o
        elif k=='question':q='Which test case is asked about?';a,bad=pick(case(s),[case(t) for t in ix.ids(nm.case[s][0])]+[case(t) for t in ('01','14','25') if t!=s])
        elif k=='done':q='Which function was fixed?';a,bad=pick(nm.of[ix.changed[rev]],F)
        elif k=='finding':
            q='Which functions have the reported fault?';me=[nm.of[f] for f,_ in ix.findings(s)];a=' and '.join(me)
            o=[x for x in F if x not in me];r.shuffle(o);bad=[me[0]+' and '+o[0],o[1],o[2]] if len(me)==1 else [me[0]+' only',me[1]+' only',o[0]]
        elif k=='ruling':
            f=nm.of[s];q='What does the message do?';o=r.choice([x for x in F if x!=f]);a=f'refuses how {f} behaves now'
            bad=[f'accepts how {f} behaves now',f'refuses how {o} behaves now',f'says {f} is fixed']
        elif k=='reason':
            f=nm.of[s];q='Why was the change made?';a='tabs stayed in the labels after trimming spaces';bad=['labels lost their inner spaces','the tests were too slow','another function needed it']
        elif k=='handoff':
            q='What must be reviewed?';a='the clean and clock files' if s else 'the patch of the newest commit';bad=['the full test log','the levels file','only the clean file'] if s else ['the full test log','the clock file as a whole','the test file']
        opts=[a,*bad];assert len(set(opts))==4,(i,opts);r.shuffle(opts)
        out.append(dict(number=i,q=q,options=opts,right='ABCD'[opts.index(a)]))
    return out
def facts():
    """The same neutral record for every writer. Long names, no wording of any form."""
    out=[]
    for i,(k,rev,s,why,n) in enumerate(deck,1):
        x={'n':i,'commit':ix.rev[rev]}
        T=lambda s:[ix.rows[t] for t in ix.scopes(s)] if s!='*' else 'entire suite'
        if k=='order':x|={'kind':'please run tests','which':T(s)}
        elif k=='question':x|={'kind':'question: does it pass','which':T(s)}
        elif k=='done':x|={'kind':'function was repaired','which':[ix.rows[ix.changed[rev]]]}
        elif k=='blocked':x|={'kind':'work cannot go on','which':T(s),'cause':why}
        elif k=='reason':x|={'kind':'why the code was altered','which':T(s),'cause':why}
        elif k=='ruling':x|={'kind':'current behavior not accepted','which':T(s),'cause':why}
        elif k=='finding':x|={'kind':'fault discovered','which':[ix.rows[f] for f,_ in ix.findings(s)],'cause':why}
        elif k=='handoff':x|={'kind':'please take over the review','which':'complete test log' if s=='*' else T(s) if s else 'full patch'}
        elif k=='test':
            gs=ix.testrows(s);x|={'kind':'test result','which':'entire suite' if s[0]=='*' else [ix.rows[f] for f,_ in gs],'failed':[ix.rows[t] for _,fs in gs for t in fs]}
        if n:x['add word for word']=n
        out.append(json.dumps(x,ensure_ascii=False))
    return out
ULTRA='Caveman ultra: drop articles, filler and hedging. Fragments OK. Strip conjunctions when cause and effect stay clear. One word when one word is enough. State each fact once. No invented abbreviations, no arrows. Function names, numbers and errors exact. Never drop not, never, no, only.'
STAMP=' Leave the commit out, the program adds it.'
READ=dict(normal='',ultra='',helped=NAMES,wjn=EXAMPLES)
WRITE=dict(normal='Write normal, complete English sentences, as to a colleague. Name the commit.',ultra=ULTRA+' Name the commit.',helped=ULTRA+' '+NAMES+' Example of a test case: split_tag nested.'+STAMP,wjn=EXAMPLES+'\n'+STAMP.strip())
def attach():
    show=lambda f:git(ROOT,'show',ix.rev['R']+':'+f)
    return ['clean.py for message 15:\n'+show('rill/clean.py'),'clock.py for message 15:\n'+show('rill/clock.py'),'Change for message 27:\n'+change(ROOT,'T',nm),'Test log for message 60:\n'+digest((D16/'logs/Z.txt').read_text(encoding='utf8'),nm)]
def read_prompt(form,upto=60):
    qs=questions()[:upto];h='You receive messages that one coding agent sent to another about a small invented Python project. Use no tools. Answer one question about each message.\n\n'
    h+=('How the messages are written:\n'+READ[form]+'\n\n') if READ[form] else ''
    h+='Messages:\n'+'\n'.join(f"{p['number']}. {p[FORMS[form]]}" for p in P[:upto])+'\n\n'
    if upto==60:h+='\n\n'.join(attach())+'\n\n'
    h+='Questions. A test case is named by its function and its case.\n'+'\n'.join(f"{q['number']}. {q['q']} "+' '.join(f'{l}) {o}.' for l,o in zip('ABCD',q['options'])) for q in qs)
    return h+'\n\nReply with one line only: every number with its letter, such as 1A 2B 3C.'
def write_prompt(form):
    return 'You are a coding agent. Send the facts below to another agent, one message for each record. Use no tools. Keep every fact. Where a record has "add word for word", end the message with that text unchanged.\n\nHow to write:\n'+WRITE[form]+'\n\nRecords:\n'+'\n'.join(facts())+'\n\nReply with 60 numbered lines only, one message a line, such as "1. ...".'
def build():
    return {f'{side}-{form}':(read_prompt if side=='read' else write_prompt)(form) for side in('read','write') for form in FORMS}
if __name__=='__main__':
    from counters import counts
    pr=build();qs=questions();D.mkdir(exist_ok=True)
    (D/'questions.json').write_bytes((json.dumps(qs,ensure_ascii=False,indent=1)+'\n').encode())
    for k,v in pr.items():(D/f'prompt-{k}.txt').write_bytes(v.encode())
    (D/'prompt-tiny.txt').write_bytes(read_prompt('normal',10).encode())
    order=[];r=random.Random(35)
    for rep in range(1,4):
        b=[f'{k}-{rep}' for k in pr];r.shuffle(b);order+=b
    fz={k:hashlib.sha256(v.encode()).hexdigest() for k,v in pr.items()}
    (D/'freeze.json').write_bytes((json.dumps(dict(model='gpt-6.3-astra',effort='medium',order=order,prompts=fz,questions=hashlib.sha256((D/'questions.json').read_bytes()).hexdigest()),indent=1)+'\n').encode())
    print({k:counts(v)[0] for k,v in pr.items()},counts((D/'prompt-tiny.txt').read_text(encoding='utf8'))[0]);print({l:sum(q['right']==l for q in qs) for l in 'ABCD'})
