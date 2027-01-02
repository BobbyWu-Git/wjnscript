"""Offline verification plus transparent arithmetic for the final report. No model API."""
from r33_counts import *
from r33_read import rules,render,read_stream
from guard11 import wait_room
import csv,io,hashlib
def verify():
    wait_room()
    rows,jobs=corpus()
    pairs=read(D/'pairs.json')
    prepared=read(D/'messages.wjn')
    own=read(D/'ownership.json')
    prices=read(D/'scores.json')
    decoded=list(read_stream(D/'messages.wjn'))
    assert len(rows)==len(own)==len(pairs)==len(decoded)==408
    assert set(prepared)=={'instructions','jobs'}
    assert all(set(x)=={'id','lines','record'} and jobs[x['id']]==x['record'] for x in prepared['jobs'])
    book=rules(prepared['instructions'])
    selected=min(read(D/'search.json'),key=lambda x:(x['total'],len(x['options']),x['payload']))
    assert set(selected['options'])==set(book['prefix'])|set(book)-{'prefix'}
    for rec in prepared['jobs']:
        v=list(render(rec['lines'],rec['record'],book))
        for i in range(1,len(v)+1):
            assert list(render(rec['lines'][:i],rec['record'],book))[-1]==v[i-1]
    protected=code=0
    for r,p,x,o in zip(rows,pairs,decoded,own):
        assert x.items()<=p.items() and r.items()<=p.items()
        assert o['text'].rstrip('\n')==p['wire']
        assert ''.join(t[1] for t in o['tokens'])==o['text']
        assert enc.encode_ordinary(o['text'])==[t[0] for t in o['tokens']]
        if r['wave']<31:assert x['plain']==r['draft']
        assert x['plain'].endswith(('.','?','!'))
        for k in ('message','plain','wire'):
            assert p[k].endswith(r['notice'])
            assert re.findall(r'`[^`]+`',p[k])==re.findall(r'`[^`]+`',r['wire'])
        protected+=bool(r['notice']);code+=len(re.findall(r'`[^`]+`',r['wire']))
    assert protected==102
    for n in range(27,33):
        g=[r for r in pairs if r['wave']==n];q=prices[str(n)]
        for k in ['message','plain','wire']:assert [2*v for v in counts(payload(g,k))]==q[k]
        assert sum(q['allocation'].values())==q['wire'][0]
        if n>30:assert read(Path(f'round{n-18}/score.json'))['ultra']['both']==q['wire']
    # New data specific to the check. No names, numbers or copy targets from the benchmark are hardcoded in the reader.
    rec='Test\n1J Juniper, 2Y yard. Times in seconds.'
    probe=[[1,'I moved z[Orange wheel] to Y. J stopped'],[2,'^1 before noon'],[3,'<check z|Do not move it.'],[4,'I set `x = one || two. keep`'],[5,'we have J17.5']]
    actual=[r['plain'] for r in render(probe,rec,book)]
    assert actual==['I moved the orange wheel to the yard. Juniper stopped.','I moved the orange wheel to the yard before noon.','I will check the orange wheel. Do not move it.','I set `x = one || two. keep`.','We have Juniper at 17.5 seconds.'],actual
    for bad in ([[1,'^1']],[[1,'^2']],[[1,'z']],[[1,'J arrived|Leave it.'],[2,'^1']],[[1,'z[cat]'],[2,'z[dog]']],[[1,'K fell']],[[1,'ok'],[1,'again']]):
        try:list(render(bad,rec,book))
        except ValueError:continue
        raise AssertionError(bad)
    print('PASS',len(decoded),'messages',len(jobs),'jobs',protected,'notices',code,'code spans. All prefixes agree, 5 fresh lines, 7 rejection cases.')
    b2=[2*n for n in counts(prepared['instructions'])]
    assert b2[0]==selected['book']
    results={}
    for label,nums in [('Draft',range(27,31)),('R31',[31]),('R32',[32]),('Primary',[31,32]),('All',range(27,33))]:
        groups=[prices[str(i)] for i in nums]
        alloc={k:sum(g['allocation'][k] for g in groups) for k in CATS}
        stats={key:list(map(sum,zip(*(g[key] for g in groups)))) for key in ['wire','message','plain']}
        n=sum(g['n'] for g in groups)
        u=stats['wire'][0]
        # Token ownership is additive. Separately re-tokenize the residue as an intentionally destructive check.
        residual={}
        for k in CATS:
            deletion=0
            for i in nums:
                s=''.join(t[1] for x in own if x['job'].startswith(str(i)+'.') for t in x['tokens'] if t[2]!=k)
                deletion+=2*cost(s)
            residual[k]=[u-alloc[k],deletion]
        results[label]=dict(n=n,**stats,allocation=alloc,residual=residual,book=b2,with_book=[a+b for a,b in zip(stats['message'],b2)])
    assert selected['payload']==results['Primary']['message'][0]
    q=read(D/'search.json')
    effects={}
    for opt in selected['options']:
        v=next(x for x in q if set(x['options'])==set(selected['options'])-{opt})
        effects[opt]=[v['payload']-selected['payload'],selected['book']-v['book'],v['total']-selected['total']]
    results['rules']=effects
    save('audit.json',results)
    for k in ('Draft','Primary','All'):print(k,results[k])
    print(effects)
    print('samples')
    for row in pairs:
        if (row['job'],row['turn']) in [('31.0',1),('31.1',3),('31.1',5),('31.2',13),('31.2',14),('32.1',6),('32.2',14),('32.2',15),('32.2',26),('32.2',39)]:
            print(row['job'],row['turn'],row['message'],'=>',row['plain'])
if __name__=='__main__':verify()
