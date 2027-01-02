"""No-network audit of saved counts, messages and decision records. No model dependencies."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
D=Path(__file__).parent/'round13'
def load(s):return json.loads((D/s).read_bytes())
def audit():
    h=load('freeze.json')
    for k,n in [('source','inputs.json'),('manifest','manifest.json')]:
        assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h[k]
    s=load('score.json');m=load('messages.json');keys=load('inputs.json')
    assert set(m)==set(s)==set(load('manifest.json')['arms']) and len(m)==7
    assert len(keys)==62 and len(set(x['kind'] for x in keys))==12
    assert Counter(x['case'] for x in keys)=={0:2,1:10,2:50}
    for a,rows in m.items():
        c=s[a]
        assert len(rows)==62 and sum(r['correct'] for r in rows)==c['right']
        assert c['unknown']==0 and c['notices']==13
        assert sum(r['short'] and r['correct'] for r in rows)==c['small']['right']
        usage=Counter()
        for role,field in [('writer','wire'),('reader','read')]:
            d=load('arms/'+a+'/'+role+'.json')
            assert d['model']=='gpt-6.3-astra' and d['effort']=='low'
            if role=='writer':assert h['prompt'][a]==d['prompt']
            assert [x.strip() for x in d['answer'][-1].splitlines() if x.strip()]==[r[field] for r in rows]
            usage.update(d['usage'])
        assert sum(usage[k] for k in ['input_tokens','output_tokens'])==c['usage']['cli']
        credits=(200*usage['input_tokens']-190*usage['cached_input_tokens']+1000*usage['output_tokens'])/1e6
        assert abs(credits-c['usage']['credits'])<1e-8
        for key,r in zip(keys,rows):
            assert key.items()<=r.items()
            assert key['notice'] in r['wire']
            assert r['correct']==(r['meaning']=='Y' and r['guard'])
        assert c['write']==c['read']==[sum(r['charged'][i] for r in rows) for i in range(4)]
        assert c['both']==[2*v for v in c['write']]
        assert c['plus_shared']==[sum(t) for t in zip(c['both'],c['book'],c['record'])]
    print('PASS: 7 arms, 434 messages, 91 full notices, 14 nonzero usage receipts, no missing grades')
    if len(sys.argv)>1:
        for i,r in enumerate(m[sys.argv[1]],1):
            print(i,r['wire'],'=>',r['read'],r['meaning'])
if __name__=='__main__':audit()
