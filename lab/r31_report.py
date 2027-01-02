"""R31 one-wave reconstruction from receipts. Input is charged, model-written output costs five times as much."""
from r31_judge import *
from r8_report import save
from replay_round5 import credits,RATES
from collections import Counter
import math,statistics
def sum4(x,y):return [p+q for p,q in zip(x,y)]
def linesok(k):
    return (D31/'arms'/k/'writer.json').exists() and (D31/'arms'/k/'reader.json').exists()
def loadpair(k):
    return [get(D31/'arms'/k/(side+'.json')) for side in ('writer','reader')]
def whole(u):
    assert RATES['Astra']==(200,10,1000)
    b=client(u);z=u['usage']
    b.update(input_fee=(z['input_tokens']-z['cached_input_tokens'])*.0002,cached_fee=z['cached_input_tokens']*.00001,
             output_fee=z['output_tokens']*.001)
    return b
def price(k,rows):
    a,b=loadpair(k);tx=answer(a);rx=answer(b);x,y=books()[k]
    assert len(a['answer'])==len(b['answer'])==1
    w=ct(tx);r=ct(tx);book=sum4(ct(x),ct(y));common=ct(context())
    records=sum4(common,common)
    assert ct(reader(k,tx))[0]>len(rows)
    usage=whole(a)+whole(b)
    assert abs(sum(usage[x] for x in ['input_fee','cached_fee','output_fee'])-usage['credits'])<1e-5
    total=sum4(w,r);setup=sum4(book,records);incl=sum4(total,setup)
    result=dict(method=k,write=w,read=r,book=book,record=records,both=total,plus_shared=incl,usage=dict(usage),right=sum(t['correct'] for t in rows),
          semantic=sum(t['meaning']=='Y' for t in rows),notices=sum(t['guard'] and bool(t['notice']) for t in rows),unknown=sum(t['meaning']=='?' for t in rows),
          content_credits=(w[0]*1000+r[0]*200)/1e6,teaching_credits=setup[0]*200/1e6,
          literal_credits=sum(ct(t['notice'])[0]*.0012 for t in rows if t['notice']),
          sender=whole(a),reader=whole(b))
    added=item_cost(tx,62)
    for i,t in enumerate(rows):
        t['standalone']=ct(t['wire']);t['charged']=added[i]
        t['short']=t['standalone'][0]<=6
        # Conservative strict subset, only the declared parts, operators, explicit numbers and punctuation, no English payload or unbound ideographs.
        t['pure']=bool(re.fullmatch(r'[ABTRLHJPCDEFGSKX0-9+=完×↑↓改比反前後→将?\s;:.,/_%°()-]+',t['wire']))
    for label,fn in [('small',lambda t:t['short']),('small_all',lambda t:max(t['standalone'])<=6),('under10',lambda t:t['standalone'][0]<=10),('pure6',lambda t:t['short'] and t['pure'])]:
        result[label]=dict(n=sum(fn(t) for t in rows),right=sum(fn(t) and t['correct'] for t in rows))
    assert list(map(sum,zip(*added)))==list(w)
    return result
def tab(title,headers,rows):
    return [title,'','| '+' | '.join(headers)+' |','|---|'+'---:|'*(len(headers)-1)]+['| '+' | '.join(map(str,r))+' |' for r in rows]+['']
def esc(v):return str(v).replace('|','&#124;').replace(chr(10),' ')
def make():
    verify();rawdata=collect();assert rawdata==get(D31/'graded.json')
    scores={k:price(k,entries) for k,entries in rawdata.items()}
    print('unavailable',set(ARMS)-scores.keys())
    write(D31/'score.json',scores);write(D31/'messages.json',rawdata)
    vs=list(scores.values())
    for v in vs:print(v['method'],v['write'],v['right'],v['small'],v['pure6'],v['usage']['cli'],v['usage']['credits'])
    t=tab('# Same facts and job record, no forwarded draft',['Arm','Wrote','Read','Both','Right / 62','Correct in ≤6','Message credits','Whole tokens','Whole credits'],[[v['method'],v['write'][0],v['read'][0],v['both'][0],v['right'],v['small']['right'],f"{v['content_credits']:.4f}",f"{v['usage']['cli']:,}",f"{v['usage']['credits']:.3f}"] for v in vs])
    save(D31/'TOP.md','\n'.join(t))
    z=tab('## First ten in the preselected mix',['#','Line as sent','Private key, including protections','Actual receiver account','Result'],[[i,esc(t['wire']),esc((t['facts']+' '+t['notice']).strip()),esc(t['read']),'pass' if t['correct'] else ('notice' if not t['guard'] else t['meaning'])] for i,t in enumerate(rawdata.get('mix',[])[:10],1)])
    save(D31/'TEN.md','\n'.join(z))
    body=t+z
    body+=tab('## All four counters, two endpoints combined',['Arm','o200k','cl100k','Qwen','DeepSeek','Max 4','Max without cl100k','Record ×2¹','Book, both¹','With setup¹'],[[v['method'],*v['both'],max(v['both']),max(v['both'][i] for i in [0,2,3]),v['record'][0],v['book'][0],v['plus_shared'][0]] for v in vs])
    body+=['¹ Setup columns use o200k and price the actual batch of three records together, with job boundaries. Book counts both copies for a packed arm, the writer-only instructions for normal, brief and ultra. The complete client already includes this setup. Never add setup a second time.','']
    body+=tab('## True price weighting',['Arm','Uncached in','Cache hits','Output','Reasoning subset','Fresh input credits','Cached credits','Output credits','Book + record credits²','Elapsed sum s'],[[v['method'],v['usage']['input']-v['usage'].get('cached',0),v['usage'].get('cached',0),v['usage']['output'],v['usage'].get('thinking',0),f"{v['usage']['input_fee']:.4f}",f"{v['usage'].get('cached_fee',0):.4f}",f"{v['usage']['output_fee']:.4f}",f"{v['teaching_credits']:.4f}",f"{v['usage']['seconds']:.1f}"] for v in vs])
    body+=['² Message credits use the writer output price and a fresh read, reconstructed from the visible line counts. The same fresh-input convention prices the shared book and record. Actual whole-client credits use the two subscription receipts with cache hits separated. They include instructions, fact inputs, the independent English account and reasoning. Author and judge overhead is excluded. These are rate-card equivalents, not extra paid calls. [OpenAI standard Codex pricing](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).','']
    body+=tab('## Short and safe',['Arm','Meaning alone','Notices verbatim','Correct incl. notices','≤6 made','≤6 right','≤6 right all counters','Signs only ≤6 right','≤10 right','Unparsed grades'],[[v['method'],v['semantic'],v['notices'],v['right'],v['small']['n'],v['small']['right'],v['small_all']['right'],v['pure6']['right'],v['under10']['right'],v['unknown']] for v in vs])
    for title,labels,func in [('Jobs',[0,1,2],lambda r:r['case']),('Kinds',TYPES,lambda r:r['kind'])]:
        body+=tab('## '+title+' · both tokens / correct out of n',['Group','n',*list(scores)],[[k,sum(func(r)==k for r in next(iter(rawdata.values()))),*[(str(sum(2*q['charged'][0] for q in rows if func(q)==k))+' / '+str(sum(q['correct'] for q in rows if func(q)==k))) for rows in rawdata.values()]] for k in labels])
    body+=['## Boundaries and limits','',
        'One session for the writer and one independent session for the reader in each arm, all gpt-6.3-astra low. One frozen queue. Same job records and same private fact notes for all seven writers. No program expansion or hidden transfer to the reader. Full raw output forwarded unchanged. A line means one update. The desks process a transcript, so later lines are visible in the batch despite the instruction to use only earlier lines. This does not isolate live sequential behavior. The two short conversations and one 50-turn talk are small, correlated samples. No population-wide quality claim.','',
        'The first 12 updates each cover a different speech act. Three independent authors invented the events after the books and shared records were frozen. Some original notes were prose, so they were normalized into the same factual fragments for all arms before dispatch. The final conditional permission was explicitly separated as a full sentence. The reader received no keys. New warnings, approvals, bans and uncertainties were required as full sentences and priced twice. A missing verbatim notice fails even if the interpretation seems sound. The independent Astra judge saw the shared record, the correct facts and anonymized accounts, never the signal or the method name. Equal readings within an item were graded together.','',
        'Six or fewer o200k tokens for the entire standalone line, with no line break, was fixed in advance. Totals include every separator. The signs-only column additionally excludes literal words and unregistered glyphs. A grade is Y for correct, F for missing facts, A for role or next action, Q for number or code, T for time or condition, W for a weakened protection and I for invention. A question mark as a grade denotes unresolved coverage.','',
        '[Manifest](manifest.json) · [Facts actually used](inputs.json) · [Original author observations](facts.json) · [Outcomes](messages.json) · [Per-side price and usage data](score.json) · [Meter](meter.jsonl)']
    save(D31/'RESULTS.md','\n'.join(body))
if __name__=='__main__':make()
