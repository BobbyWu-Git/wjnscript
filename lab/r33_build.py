"""R33. Costed deterministic rendering on existing synthetic conversations. No calls and no model weights."""
from r33_counts import *
from r33_read import fields,render,measurement,unit,cap,literal_parts,read_stream
from itertools import product
from guard11 import wait_room
from math import ceil
BASE='Initials denote record parts with articles. Restore final periods. | starts literal text. Keep notices and backticked code intact.'
RULES={'dot':'A.name means A’s name.', 'case':'Lowercase starts. Capitalized common words include the. Preserve part names.',
       'measure':'L12 B9 lists parts at values in the default unit.',
       'ref':'^3 repeats turn 3’s first statement.',
       'bind':'z[words] defines z per job.'}
PREFIX={'<':'I will','!':'I oppose','~':'I propose',':':'Correction:','+':'I found','?':'Did you'}
def legend(opts):
    return ' '.join([BASE]+[v for k,v in RULES.items() if k in opts]+[k+' '+v+'.' for k,v in PREFIX.items() if k in opts])
def spec(opts):
    return {**{k:True for k in RULES if k in opts},'prefix':{k:v for k,v in PREFIX.items() if k in opts}}
def clause(r,record,opts):
    s=r['clause']
    proper=set(re.findall(r'\b[A-Z][a-z]+\b',record.split('\n')[-1].split('. ')[0] if fields(record) else ''))
    def mod(s):
        if 'dot' in opts:s=re.sub(r'\b([A-Z])’s (?=[a-z])',r'\1.',s)
        if 'measure' not in opts:s=measurement(s,fields(record),unit(record))
        for k,v in PREFIX.items():
            if k in opts:s=re.sub(r'(^|[.!?] )'+re.escape(v)+r' (\S+)',lambda m:m[1]+min([k+m[2],k+' '+m[2]],key=cost),s)
        if 'case' in opts:
            s=re.sub(r'(^|[.!?] )([A-Z][a-z]+)\b',lambda m:m[1]+(m[2] if m[2] in proper else m[2].lower()),s)
            s=re.sub(r'\bthe ([a-z]+)\b',lambda m:cap(m[1]) if cap(m[1]) not in proper and len(m[1])>1 else m[0],s)
        return s
    return ''.join(x if j%2 else mod(x) for j,x in enumerate(literal_parts(s)))
def decorate(s,r):return s+('|'+r['notice'] if r['notice'] else '')
def draft(rows,record,opts):
    return [clause(r,record,opts) for r in rows]
def replace_names(rows,body):
    """Greedy joint search. Full declaration cost, changes priced at actual sites, no substitutions inside literals."""
    aliases=[]
    for letter in 'z':
        spans=defaultdict(list)
        for i,s in enumerate(body):
            for m in re.finditer(r'`[^`]*`|[bjkvxz]\[[^\]]+\]|(?:[A-Za-z]+(?:’s)?\b ?)+',s):
                if m[0].startswith('`') or '[' in m[0]:continue
                tokens=list(re.finditer(r'\b[A-Za-z]+(?:’s)?\b',m[0]))
                for u in range(len(tokens)):
                    for v in range(u+1,min(u+7,len(tokens))):
                        a=m.start()+tokens[u].start();b=m.start()+tokens[v].end()
                        term=s[a:b]
                        if re.search(r'\b[A-Z]\b|\b[bjkvxz]\b',term) or term.count(' ')<1:continue
                        if term.lower().split()[0] in ('the','a','an','i','was','of','to','from','on','in','with','is','at','for','and','by','did','you','my','that','if','as','only'):continue
                        if term.lower().split()[-1] in FUN:continue
                        spans[term].append((i,a,b))
        best=0;choice=None
        for term,pos in spans.items():
            if len({i for i,a,b in pos})<2:continue
            temp=body[:]
            inserted=False
            for i in sorted(set(i for i,_,_ in pos)):
                sub=term
                v=body[i]
                a=next(a for ii,a,b in pos if ii==i)
                temp[i]=v[:a]+(letter if inserted else letter+'['+sub+']')+v[a+len(sub):];inserted=True
            gain=sum(cost(decorate(x,r)+'\n')-cost(decorate(y,r)+'\n') for x,y,r in zip(body,temp,rows) if x!=y)
            if gain>best:best=gain;choice=(term,temp)
        if not choice:break
        term,body=choice;aliases.append((letter,term,best))
    return body,aliases
def reuse(rows,body,opts):
    if 'ref' in opts:
        prior={}
        for i,(r,s) in enumerate(zip(rows,body)):
            head=re.split(r'[.?!] ',s)[0]
            if not r['notice'] and '`' not in s:prior.setdefault(head,r['turn'])
            for key,turn in list(prior.items()):
                if turn>=r['turn'] or not s.startswith(key) or (len(key)<len(s) and s[len(key)] not in ' .'):continue
                alt='^'+str(turn)+s[len(key):]
                if cost(alt)<cost(body[i]):body[i]=alt
    if 'bind' in opts:return replace_names(rows,body)
    return body,[]
def encode(groups,jobs,opts):
    msg=[];aliases={}
    for j,rs in groups.items():
        rec=jobs[j]
        base=draft(rs,rec,opts)
        body,log=reuse(rs,base,opts)
        if log:aliases[j]=log
        msg.extend(decorate(s,r) for s,r in zip(body,rs))
    return msg,aliases
def pair(rows,arr):
    return 2*sum(cost('\n'.join(s for s,r in zip(arr,rows) if r['wave']==n)) for n in sorted(set(r['wave'] for r in rows)))
def pack(groups,jobs,msg,opts):
    i=0;dialogs=[]
    for job,r in groups.items():
        dialogs.append(dict(id=job,record=jobs[job],lines=[[x['turn'],item] for x,item in zip(r,msg[i:i+len(r)])]));i+=len(r)
    assert i==len(msg)
    return dict(book=spec(opts),instructions=legend(opts),jobs=dialogs)
def renderall(doc):
    return [q['plain'] for j in doc['jobs'] for q in render(j['lines'],j['record'],doc['book'])]
def grouped(rows):
    z=defaultdict(list)
    for r in rows:z[r['job']].append(r)
    return z
def search(rows,jobs):
    groups=grouped(rows);keys=list(RULES)+list(PREFIX)
    baseline=renderall(pack(groups,jobs,encode(groups,jobs,{'measure'})[0],{'measure'}))
    trials=[];best=None
    # Search all four structural features. Greedily admit price-positive prefix sets from both endpoints.
    done={}
    def test(opts):
        nonlocal best
        opts=frozenset(opts)
        if opts in done:return done[opts]
        msg,log=encode(groups,jobs,opts)
        doc=pack(groups,jobs,msg,opts)
        back=renderall(doc)
        if back!=baseline:
            idx=next(i for i,(a,b) in enumerate(zip(back,baseline)) if a!=b)
            raise ValueError((opts,idx,back[idx],baseline[idx],msg[idx]))
        p=pair(rows,msg);b=2*cost(legend(opts))
        trial=dict(options=sorted(opts),payload=p,book=b,total=p+b,aliases=log)
        trials.append(trial)
        rank=(p+b,len(opts),p)
        if not best or rank<best[0]:best=rank,doc,trial
        done[opts]=rank
        return rank
    for mask in product([0,1],repeat=len(RULES)):
        opts={k for k,b in zip(RULES,mask) if b}
        test(opts)
    seed=set(best[2]['options'])
    for opts in [seed,seed|set(PREFIX)]:
        while True:
            nxt=min([opts]+[opts^{k} for k in keys],key=test)
            if test(nxt)>=test(opts):break
            opts=nxt
    for k in best[2]['options']:test(set(best[2]['options'])-{k})
    save('search.json',trials)
    print('trials',len(trials),'best',best[2]);print('base',trials[0])
    return best[1],baseline
def run():
    wait_room()
    rows,jobs=corpus();alloc=annotate(rows)
    main=[r for r in rows if r['wave']>=31]
    doc,baseline=search(main,jobs)
    old=[r for r in rows if r['wave']<31]
    # Historical draft jobs have no labeled parts. Hold their complete reference sentences fixed.
    opts=set(k for k in doc['book'] if k!='prefix')|set(doc['book']['prefix'])
    arch=[]
    for j,rs in grouped(old).items():
        whole=[]
        for r in rs:
            sentence=r['draft']
            a=sentence[:len(sentence)-len(r['notice'])].rstrip().removesuffix('.')
            full='|'+sentence
            m=decorate(clause(dict(clause=a),jobs[j],opts),r)
            try:
                if renderall(pack({j:[r]},jobs,[m],opts))!=[sentence] or cost(full)<cost(m):m=full
            except ValueError:m=full
            whole.append(m)
        if 'bind' in opts:
            a=[m.split('|')[0] if '|' not in r['draft'] else '' for r,m in zip(rs,whole)]
            cand,_=replace_names(rs,a)
            alt=[m if x==y else y+m[len(x):] for x,y,m in zip(a,cand,whole)]
            try:
                if renderall(pack({j:rs},jobs,alt,opts))==[x['draft'] for x in rs] and cost('\n'.join(alt))<cost('\n'.join(whole)):whole=alt
            except ValueError:pass
        arch.extend(whole)
    doc['jobs']=pack(grouped(old),jobs,arch,opts)['jobs']+doc['jobs']
    # Store no extra side dictionary. The reader derives options from the exact text that was charged.
    doc.pop('book')
    save('messages.wjn',doc)
    decode=list(read_stream(D/'messages.wjn'))
    assert [x['plain'] for x in decode]==[r['draft'] for r in old]+baseline
    data=[]
    for r,z in zip(rows,decode):
        assert r['turn']==z['turn'] and r['job']==z['job']
        assert all(r['notice'] in z[f] for f in ('message','plain'))
        assert all(re.findall(r'`[^`]+`',r['wire'])==re.findall(r'`[^`]+`',z[f]) for f in ('message','plain')),(r,z)
        data.append({**r,**z})
    save('pairs.json',data)
    save('BOOK.md','# WJNscript · counted rule\n\n'+doc['instructions']+'\n')
    def escape(s):return s.replace('|','&#124;').replace('`','&#96;')
    save('ALL.md','# WJNscript · all existing exchanges\n\n|Job.turn|Sent|Plain reading|\n|---|---|---|\n'+'\n'.join(f"|{x['job']}.{x['turn']}|{escape(x['message'])}|{escape(x['plain'])}|" for x in data)+'\n')
    scores={}
    for n in range(27,33):
        q=[x for x in data if x['wave']==n]
        scores[n]={k:[2*j for j in counts(payload(q,k))] for k in ['wire','message','plain']}
        scores[n]['allocation']={k:2*alloc[n][k] for k in CATS}
        scores[n]['n']=len(q)
        print(n,scores[n])
    save('scores.json',scores)
    print(doc['instructions']);print('notices',sum(bool(r['notice']) for r in rows))
if __name__=='__main__':run()
