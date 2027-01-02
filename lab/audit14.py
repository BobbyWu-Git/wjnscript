"""No-network audit of R32 saved inputs, missing calls, decisions and visible cost accounting."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys,csv
D=Path(__file__).parent/'round14'
def load(s):return json.loads((D/s).read_bytes())
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit():
    h=load('freeze.json')
    assert hashfile(D/'freeze.json')=='a33fd1d5033b0e2a0da7dee839866aa243a27b2296373a7c9fddc45ac5ad5773'
    for k,n in [('source','inputs.json'),('manifest','manifest.json')]:
        assert hashfile(D/n)==h[k]
    for k,n in h['scripts'].items():assert hashfile(D.parent/k)==n
    man=load('manifest.json')
    assert hashfile(D/'priced.json')==man['price_source']
    with (D/'priced.csv').open(encoding='utf8') as f:
        rows=list(csv.reader(f))
        assert len(rows)==1127 and all(len(r)==13 for r in rows)
    assert load('intact.json')['counts']['contexts']==899 and load('intact.json')['counts']['o200k shorter']==0
    s=load('score.json');m=load('messages.json');keys=load('inputs.json')
    assert set(m)==set(s)<=set(man['arms']) and len(man['arms'])==5
    assert len(keys)==62 and len(set(x['kind'] for x in keys))==12 and sum(bool(x['notice']) for x in keys)==8
    assert Counter(x['case'] for x in keys)=={0:2,1:10,2:50}
    ok=Counter();n=0
    for a in man['arms']:
        for role in ('writer','reader'):
            file='arms/'+a+'/'+role+'.json'
            if not (D/file).exists():
                assert a not in m
                print(a,role,'no receipt');continue
            d=load(file)
            if role=='writer':assert h['prompt'][a]==d['prompt']
            if d.get('error'):
                print(a,role,d['error'])
                assert a not in m;continue
            assert d['model']=='gpt-6.3-astra' and d['effort']=='low'
            assert d['usage']['input_tokens']>0 and d['usage']['output_tokens']>0
            ok[role]+=1
        if a not in m:continue
        rows=m[a];c=s[a]
        assert len(rows)==62 and sum(r['correct'] for r in rows)==c['right']
        assert sum(r['meaning']=='?' for r in rows)==c['unknown']
        assert sum(r['short'] and r['correct'] for r in rows)==c['small']['right']
        usage=Counter()
        for role,field in [('writer','wire'),('reader','read')]:
            d=load('arms/'+a+'/'+role+'.json')
            assert [x.strip() for x in d['answer'][-1].splitlines() if x.strip()]==[r[field] for r in rows]
            usage.update(d['usage'])
        assert sum(usage[k] for k in ['input_tokens','output_tokens'])==c['usage']['cli']
        credits=(200*usage['input_tokens']-190*usage['cached_input_tokens']+1000*usage['output_tokens'])/1e6
        assert abs(credits-c['usage']['credits'])<1e-8
        for key,r in zip(keys,rows):
            assert key.items()<=r.items()
            assert r['guard']==(key['notice'] in r['wire'])
            n+=bool(key['notice']) and r['guard']
            assert r['correct']==(r['meaning']=='Y' and r['guard'])
        assert c['write']==c['read']==[sum(r['charged'][i] for r in rows) for i in range(4)]
        assert c['both']==[2*v for v in c['write']]
        assert c['plus_shared']==[sum(t) for t in zip(c['both'],c['book'],c['record'])]
        assert c['book']==[u+v for u,v in zip(man['books'][a]['writer'],man['books'][a]['reader'])]
    v=load('illustration.json')
    assert v['ultra']==[938,942,965,984] and v['event_in_ultra']==[921,925,948,967]
    grades=[json.loads(p.read_bytes()) for p in (D/'grades').glob('*.json')]
    g=[x for x in grades if x.get('usage')]
    for d in g:assert d['model']=='gpt-6.3-astra' and d['effort']=='low'
    print('blind groups',len(g),'client tokens',sum(x['usage']['input_tokens']+x['usage']['output_tokens'] for x in g))
    print('PASS saved evidence:',len(m),'/ 5 pairs,',62*len(m),'readbacks,',n,'full notices,',sum(ok.values()),'valid desk receipts,',sum(x['unknown'] for x in s.values()),'unparsed paired grades')
    if len(sys.argv)>1:
        for i,r in enumerate(m[sys.argv[1]],1):print(i,r['wire'],'=>',r['read'],r['meaning'])
if __name__=='__main__':audit()
