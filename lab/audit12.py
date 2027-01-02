"""No-network audit of the stored comparison. Python standard library, no subscription required.
It verifies receipt links, denominators, stored arithmetic and verbatim service behavior,
not the semantic judgement of an independent model.
"""
from pathlib import Path
from collections import Counter
import json,hashlib
BASE=Path(__file__).parent/'round12'
def get(p):return json.loads(p.read_bytes())
def raw(d):
    t=d['answer'];return t[-1] if isinstance(t,list) else t
def digest(s):return hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()
def audit(stage):
    path=BASE/stage;meta=get(path/'manifest.json');f=get(path/'freeze.json')
    for name in ('manifest.json','frozen-input.json'):assert digest((path/name).read_bytes())==f[name]
    methods={r['id']:r for r in meta['arms']}
    for k,v in methods.items():
        if v['family']=='control':continue
        assert digest(get(path/'books'/f'{k}.json'))==v['book']
    data=get(path/'graded.json');table=get(path/'scores.json')['table']
    jobs=get(path/'frozen-input.json');ref={(m['conv'],m['turn']):m for j in jobs for m in j['messages']}
    assert len(ref)==96 and len(jobs)==8 and sorted(Counter(m['kind'] for m in ref.values()).values())==[8]*12
    files={k:{(x['id'],x['page']):x for x in get(path/(k+'-jobs.json'))} for k in ('writer','reader')}
    missing=Counter()
    for a,i,n,why in data['missing']:missing[a]+=n
    seen=set()
    for t in table:
        k=t['id'];rr=[v for v in data['rows'] if v['arm']==k]
        assert t['covered']==len(rr) and len(rr)+missing[k]==96
        assert t['ok']==sum(v['verdict']=='Y' for v in rr)
        assert t['exact']==sum(v['received']==v['reference'] for v in rr)
        assert t['tokens']==[sum(v['write'][i]+v['read'][i] for v in rr) for i in range(4)]
        client=0
        for i in sorted({v['page'] for v in rr}):
            records=[v for v in rr if v['page']==i]
            folder=path/'arms'/k/str(i)
            tx=get(folder/'writer.json');rx=get(folder/'reader.json')
            for label,receipt in [('writer',tx),('reader',rx)]:
                assert files[label][k+'-'+str(i),i]['prompt']==receipt['prompt']
                assert receipt['model']=='gpt-6.3-astra' and receipt['effort']=='low'
                if receipt.get('cloud'):
                    assert tx['worker']!=rx['worker']
                else:
                    u=receipt['usage'];assert u['input_tokens'] and u['output_tokens']
                    client+=u['input_tokens']+u['output_tokens']
            markers=''.join(raw(tx).split())
            for idx,v in enumerate(records):
                uid=k,v['conv'],v['turn'];assert uid not in seen;seen.add(uid)
                assert v['reference']==ref[uid[1:]]['reference']
                assert v['notice'] in v['wire']
                assert v['seq']==idx
                if stage=='r30' and k=='winner':
                    assert len(markers)==len(records)
                    if v['wire']!=v['reference']:
                        prefix={'反':'I disagree with ','改':'I changed ','记':'I found ','?':'Can you '}
                        assert v['wire'][0]==markers[idx]
                        assert prefix[markers[idx]]+v['wire'][1:]==v['reference']
        assert t['totals'].get('cli',0)==client
    assert len(seen)==len(data['rows'])
    print(stage,'PASS',len(methods),'arms',len(seen),'returned message pairs',len(data['missing']),'missing pages')
if __name__=='__main__':
    for k in ('r27','r28','r29','r30'):audit(k)
