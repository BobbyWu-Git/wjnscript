"""Blind assessment of changed knowledge and next actions against the original fact keys."""
from r32_trial import *
from guard11 import batch
from collections import Counter
import random
def normal(s):
    return ' '.join(unicodedata.normalize('NFC',s).translate(str.maketrans("‘’“”","''\"\"")).split())
def guarded(m,w):
    return not m['notice'] or normal(m['notice']) in normal(w)
def pairs():
    ms=get(D32/'inputs.json');out={}
    for arm in ARMS:
        path=D32/'arms'/arm
        if not all((path/f'{x}.json').exists() for x in ('writer','reader')):continue
        tx,rx=(get(path/f'{x}.json') for x in ('writer','reader'))
        if 'error' in tx or 'error' in rx:continue
        wire=parse_lines(answer(tx));read=parse_lines(answer(rx))
        if not wire or not read:continue
        out[arm]=list(zip(wire,read))
    return ms,out
BLIND="""Fictional evaluation. No tools or actions. Compare each receiver's English interpretation against the complete new fact key for that turn. The reporting desk is called sender, the receiving desk is called receiver, you or first person I in the responses. The key uses I for sender and you for receiver. The names in the shared record are equivalent to their aliases. Keep track of who does what. Accept exact meaning in different words, including number words, a clear equivalent intention and harmless pronoun or voice changes. Pronouns should resolve against earlier turns. All new information must survive: specific object and source, quantity, units, scope, timing, role, causal link, restriction, uncertainty or approval, question or request and next step. If there is no assigned step, no invented action is needed. Do not require repeating unchanged shared knowledge or a previously reported fact. No penalty for lack of politeness or any particular style. Reject an unsupported new material fact, a changed question, or a missing mandatory action. Evaluate each candidate independently. Return exactly one row per key: row number then one capital letter per response in order, no separators inside the letters. Y fully correct, F fact loss, A role or action or question, Q quantity or code, T timing or condition, W protection or uncertainty, I invention. No explanations.
"""
def tasks():
    ms,z=pairs();out=[];rng=random.Random(270131)
    # Same response to the same data receives the same assessment. No hidden method indicators.
    for i in range(0,len(ms),10):
        texts=[];attach=[]
        for n,k in enumerate(range(i,min(len(ms),i+10)),1):
            m=ms[k];keys=defaultdict(list)
            for a,v in z.items():keys[v[k][1]].append(a)
            rows=list(keys);rng.shuffle(rows)
            texts.append(f"{n} KEY (job {m['case']+1}, turn {m['turn']}) {m['facts']} {m['notice']}\n"+'\n'.join(f"{j+1}) {s}" for j,s in enumerate(rows)))
            attach.append([(k,keys[x]) for x in rows])
        q=BLIND+'\nSHARED RECORDS\n'+'\n'.join(f"{j+1}. {r}" for j,r in enumerate(RECORDS))+'\n'+'\n'.join(texts)
        out.append((i,q,attach))
    return out
def parse_grades(r):
    import re
    d={}
    for line in r.strip().splitlines():
        m=re.fullmatch(r'(\d+)[.):\s-]+([YFAQTWI ,]+)[.]?',line.strip().upper())
        if m:d[int(m[1])]=re.sub('[ ,]','',m[2])
    return d
def collect():
    ms,z=pairs()
    if not z:return {}
    scores={a:['?']*len(ms) for a in z}
    for i,q,keys in tasks():
        p=D32/'grades'/f'{i}.json'
        if not p.exists():continue
        d=get(p)
        if 'error' in d:continue
        assert d['prompt']==sha(q)
        votes=parse_grades(answer(d))
        for n,row in enumerate(keys,1):
            v=votes.get(n,'')
            if len(v)!=len(row):continue
            for (index,arms),grade in zip(row,v):
                for a in arms:scores[a][index]=grade
    rows={a:[] for a in z}
    for a,items in z.items():
        for i,((w,r),m) in enumerate(zip(items,ms)):
            exact=guarded(m,w)
            rows[a].append(dict(**m,wire=w,read=r,guard=exact,meaning=scores[a][i],correct=exact and scores[a][i]=='Y'))
    print([(k,sum(v['correct'] for v in r),sum(not v['guard'] for v in r),sum(v['meaning']=='?' for v in r)) for k,r in rows.items()])
    return rows
def one(i,q,k):
    import run12
    p=D32/'grades'/f'{i}.json'
    if p.exists():return
    try:run12.local('r32',f'blind grade {i}',p,q,71)
    except (PermissionError,ConnectionError) as e:write(p,dict(error=type(e).__name__,prompt=sha(q)))
def grade():
    import run12
    run12.BASE=D32
    ms,z=pairs();print('received',list(z))
    if not z:raise RuntimeError('no complete pairs')
    batch(one,tasks(),2)
    write(D32/'graded.json',collect())
    run12.meter('r32','end of single wave',71,True)
if __name__=='__main__':grade()
