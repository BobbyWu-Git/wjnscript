"""Recompute audit results using the real Git history and live local tests only. No model imports."""
import statistics,sys,subprocess,json,re,hashlib,html
from r34_codec import Index,unpack,tell,encode,LET,REVS
from r34_fixture import D,ROOT,git,files,save,run_tests
from counters import counts
def load(f):return json.loads((D/f).read_bytes())
def check():
    book=load('book.json');signs=book['signs'];history=load('history.json')
    ix=Index(ROOT,book['anchor']);early=Index(ROOT,history[4]['commit'])
    assert ix.rows.items()>=early.rows.items() and ix.changed.items()>=early.changed.items()
    assert len(ix.rows)==57 and len(ix.history)==11
    assert not git('remote') and not git('status','--porcelain')
    assert history[-1]['commit']==git('rev-parse','HEAD').strip()
    src=files(10)
    assert all((ROOT/p).read_bytes()==s.encode() for p,s in src.items())
    final=run_tests()
    assert re.search(r'Ran 30 tests',final) and final.rstrip().endswith('OK')
    def statuses(log):
        return dict(re.findall(r'^(test_\w+) \(.*?\) \.\.\. (FAIL|ok)$',log,re.M))
    passed=0;logs={}
    for item,h in zip(history,ix.history,strict=True):
        r=item['id'];assert h==item['commit']
        st=statuses((D/'logs'/f'{r}.txt').read_text(encoding='utf8'))
        assert len(st)==30 and set(st)==set(ix.test.values())
        assert sum(x=='ok' for x in st.values())==item['passed']>passed
        passed=item['passed'];logs[r]=st
    assert statuses(final)==logs['Z']
    rows=load('pairs.json');assert len(rows)==60
    expected=load('mix.json')
    assert all(sum(q['kind']==k for q in rows)==v['sample'] for k,v in expected['kinds'].items())
    checks=notices=0
    for x in rows:
        k,r,s,w,n=unpack(x['wjn'],signs,ix)
        assert x['kind']==k and tell((k,r,s,w,n),ix)==x['normal']
        assert encode(x['normal'],signs,ix)==x['wjn']
        if n:
            notices+=1
            assert all(x[a].endswith(n) for a in ['normal','ultra','short','wjn'])
        if k=='test':
            for tag,fs in ix.testrows(s):
                for case in ix.ids(tag):
                    checks+=1
                    assert (case in fs)==(logs[r][ix.rows[case]]=='FAIL')
        if k=='finding':
            for tag,line in ix.findings(s):
                assert any(logs[r][ix.rows[t]]=='FAIL' for t in ix.ids(tag))
        if k=='done':
            assert all(logs[r][ix.rows[t]]=='ok' for t in ix.ids(ix.changed[r]))
    bad=['=PAB9','=PAB7','=PAB00','+P','!PA9 wrong line','>P99','?O05','-QA','>PA|','>PAA','+QA']
    for s in bad:
        try:unpack(s,signs,ix)
        except (KeyError,ValueError):continue
        raise AssertionError(s)
    assert len(set(signs.values()))==9 and all(all(c==1 for c in counts(g)) for g in signs.values())
    measure=load('cost.json');opens=load('opens.json')
    assert sum(x['tokens'][0] for x in opens)==730
    for a,t in measure.items():
        two=[2*sum(u) for u in zip(*(counts(x[a]) for x in rows))]
        assert two==t['both']
        assert len(t['lookup_rows'])==len(set(t['lookup_rows']))
        rule=counts(book['books'][a]);names=counts('\n'.join(t['lookup_rows']))
        assert [two[i]+2*rule[i]+names[i]+sum(x['tokens'][i] for x in opens) for i in range(4)]==t['all']
    assert 4*measure['wjn']['all'][0]>3*measure['ultra']['all'][0]
    trials=[]
    for i in range(1,11):
        receipts=[json.loads((D.parent/'round10'/'review'/'runs'/f'{i:02}-normal'/f'{stage}.json').read_bytes())['usage'] for stage in ('choose','file')]
        trials.append([sum(r[k] for r in receipts) for k in ('input_tokens','cached_input_tokens','output_tokens')])
    # Two arms with a pair of calls each, only a planning estimate.
    inp,cached,_=[2*statistics.mean(c) for c in zip(*trials)]
    out=4*600
    plan=dict(calls=4,input=inp,cached=cached,output_allowance=out,combined=inp+out,
              credits=((inp-cached)*200+cached*10+out*1000)/1e6,no_cache=(inp*200+out*1000)/1e6)
    save(D/'audit.json',dict(entities=len(ix.rows),commits=len(ix.rev),historical_results=330,final=passed,reported_results=checks,
        languages=len(rows),protected=notices,malformed_rejected=len(bad),plan=plan))
    print(f'PASS: {len(ix.rows)} IDs, stable at prefix T. 11 commits, 330 test outcomes, final {passed}/30. {checks} reported outcomes agree. 60/60 reversible, {notices} protections verbatim, {len(bad)} invalid messages rejected. Four counters reconciled.')
    print(plan)
if __name__=='__main__':check()
