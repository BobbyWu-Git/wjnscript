"""Frozen meaning judgement. No method identifiers or book in the blinded key check."""
from r27_race import *
import unicodedata
def same(a,b):
    return ' '.join(unicodedata.normalize('NFC',a).split())==' '.join(unicodedata.normalize('NFC',b).split())
def seal_inputs(stage):
    p=D/stage;rows=[]
    for i in range(8):
        f=get(p/'authors'/f'{i}.json')
        try:x=parse12(stage,i,f)
        except ValueError:x=parse12(stage,i,get(p/'authors'/f'{i}-other.json'),1)
        rows.append(x)
    ms=[m for j in rows for m in j['messages']]
    assert Counter(m['kind'] for m in ms)=={k:8 for k in TYPES}
    write(p/'frozen-input.json',rows)
    print('coverage',len(ms),'notice only',sum(m['prose']=='.' for m in ms),'notices',sum(bool(m['notice']) for m in ms))
    for m in ms:
        if number(m['prose'])!=number(m['facts']):print('number format',m['conv'],m['turn'],m['prose'],m['facts'])
SYSTEM="""Fictional semantic accuracy test. No tools or apps. Each independent row has a source S and what the receiving agent recorded R. Judge only the meaning. Equivalent synonyms, clauses reordered, changing politeness or tense without changing timing, numbers in words, or implied subjects clear from context are fine. Mark a row wrong for loss or invention of a material fact, role, causal direction, timing, number, condition, code or scope, changed question/intent, or any loss or weakening of a warning, doubt, ban or approval. Output ONE verdict per row, number then letter. Y correct, Q quantity or code, F lost fact, I invention, W warning or doubt, A action/actor/question, T timing/condition. No commentary.
"""
def source_rows(stage,only=None):
    data=packets12(stage);rows=[];missing=[]
    for a in get_arms(stage):
        if only and a['id'] not in only:continue
        for i,j in enumerate(data):
            p=pathof(stage,a,i)
            def load(role):
                if not (p/(role+'.json')).exists():return None
                d=get(p/(role+'.json'))
                return None if 'error' in d else d
            tx=load('writer');rx=load('reader')
            n=len(j['items'])
            if not (tx and rx):
                missing.append([a['id'],i,n,'writer' if not tx else 'reader']);continue
            t=text_of(tx);wire=deliver(j,t)
            assert wire and tx['prompt']==sha(prompt12(stage,a,j)) and rx['prompt']==sha(receive12(stage,a,j,wire))
            if tx.get('worker'):assert tx.get('worker')!=rx.get('worker')
            read=text_of(rx);seen=parse(read,n)
            if not all(seen) and same(' '.join(wire),read):seen=wire
            writes=item_cost(t,n);reads=item_cost('\n'.join(wire),n)
            # Include pre-output in both full-client and writer counts.
            extra=[sum(ct(x)[h] for x in tx.get('pre',[])) for h in range(4)]
            bill=Counter();calls=[tx,rx]
            for d0,rawq in zip(calls,[prompt12(stage,a,j),receive12(stage,a,j,wire)]):
                bill.update(dict(visible=ct(rawq)[0]+ct(text_of(d0))[0]+sum(ct(q)[0] for q in d0.get('pre',[])),wait=d0['seconds']))
                if d0['usage']['input_tokens']:bill.update(client(d0))
            for ix,(m,s,r,wr,rd) in enumerate(zip(j['items'],wire,seen,writes,reads)):
                if ix==0:wr=list(map(sum,zip(wr,extra)))
                verdict='M' if not r else 'W' if m['notice'] and m['notice'] not in s else 'Y' if same(r,m['reference']) else None
                grade_id=sha(json.dumps([m['reference'],r],ensure_ascii=False))
                rows.append(dict(arm=a['id'],page=i,seq=ix,**m,wire=s,received=r,write=wr,read=rd,both=list(map(sum,zip(wr,rd))),exact=m['reference']==r,verdict=verdict,gid=grade_id,bill=dict(bill) if ix==0 else {}))
    return rows,missing
def judging(stage,rows,group_size=22):
    cand={v['gid']:(v['reference'],v['received']) for v in rows if not v['verdict']}
    order0=sorted(cand);random.Random(4850).shuffle(order0)
    jobs=[]
    for j in range(0,len(order0),group_size):
        ids=order0[j:j+group_size]
        task=SYSTEM+'\n'.join(f'{num} S {cand[k][0]} R {cand[k][1]}' for num,k in enumerate(ids,1))
        m=len(jobs)
        jobs.append(dict(id=f'blind{m}',lane=f'panel{m%15}',role='judge',page=m,out=D/stage/'judges'/f'{m}.json',prompt=task,gids=ids))
    for i,x in enumerate(jobs):x['last']=i+15>=len(jobs)
    return jobs
def verdicts(jobs):
    allv={}
    for t in jobs:
        if not t['out'].exists():continue
        d=get(t['out'])
        if 'error' in d:continue
        assert d['prompt']==sha(t['prompt'])
        keyed=defaultdict(list)
        for i,y in re.findall(r'(?i)(?<!\d)(\d+)[.:\s)-]*([YQFIWAT])(?![a-z])',text_of(d)):
            keyed[int(i)].append(y.upper())
        for i,k in enumerate(t['gids'],1):
            if len(keyed[i])==1:allv[k]=keyed[i][0]
    return allv
def evaluate(stage,limit,where):
    p=D/stage
    assert get(p/'freeze.json')==ledger_input(stage)
    rows,miss=source_rows(stage)
    jobs=judging(stage,rows)
    print('joined',len(rows),'missing groups',len(miss),'blind checks',len(jobs),flush=True)
    if where=='local':runloc(stage,jobs,limit)
    else:group(stage,'blind grading',jobs,limit)
    known=verdicts(jobs)
    for r in rows:r['verdict']=r['verdict'] or known.get(r['gid'],'?')
    write(p/'graded.json',dict(missing=miss,rows=rows))
    print('verdicts',Counter(v['verdict'] for v in rows),flush=True)
if __name__=='__main__':
    if sys.argv[2]=='seal':seal_inputs(sys.argv[1])
    else:evaluate(sys.argv[1],int(sys.argv[2]),sys.argv[3])
