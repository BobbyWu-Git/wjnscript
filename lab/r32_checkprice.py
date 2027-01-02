"""Offline audit of the frozen word prices. No inference. Rebuild human CSV headers from the immutable data."""
from r32_price import *
from r32_plan import palette
import json
from guard11 import wait_room
D=D32
def run():
    wait_room()
    assert sha((D/'priced.json').read_bytes())==get(D/'manifest.json')['price_source']
    words=palette()
    assert words==list((D/'books/mix.txt').read_text(encoding='utf8').splitlines()[-1].split())
    names='o200k cl100k Qwen DeepSeek'.split()
    for p in ['prices','priced']:
        buf=io.StringIO()
        w=csv.writer(buf,lineterminator='\n')
        table=get(D/(p+'.json'))
        w.writerow(['English','Language','Word','Occurrences',*names,*['max change '+k for k in names],'admitted'])
        for v in table:w.writerow([v['english'],v['source'],v['word'],v['sites'],*v['bare'],*v['max_delta'],v['keep']])
        assert list(csv.reader(io.StringIO(buf.getvalue())))[1:]==list(csv.reader(io.StringIO((D/(p+'.csv')).read_text(encoding='utf8'))))[1:]
        save(D/(p+'.csv'),buf.getvalue())
    chosen=[0,2,3]
    assert len(table)==1126
    fs=[re.sub(r'\x60[^\x60]*\x60','',x['facts']) for x in get(D/'inputs.json')]
    sums=Counter()
    dist=Counter();win=[]
    for t in table:
        k=t['english'];word=t['word']
        ok=all(t['bare'][j]==1 and t['bare'][j]<=t['base'][j] and t['max_delta'][j]<=0 for j in chosen)
        assert ok==t['keep']
        if not ok:continue
        if word not in words:continue
        sums['listed pairs']+=1
        sums['bare win o200k']+=t['base'][0]>1
        rx=re.compile(r'(?<!\w)'+re.escape(k)+r'(?!\w)',re.I)
        ds=[]
        for q in fs:
            for m in rx.finditer(q):
                a,b=q[:m.start()],q[m.end():]
                def change(z):return tuple(x-y for x,y in zip(ct(z+word+b),ct(q)))
                d=change(a)
                if t['source'] in ('Chinese','Japanese','Korean'):
                    dn=change(a.rstrip(' '))
                    if max(dn[j] for j in chosen)<=0:d=dn
                ds.append(d)
                if d[0]<0:win.append([q,k,t['source'],word,d])
                dist[tuple(d[j] for j in chosen)]+=1
                sums['sites tested']+=1
                sums['sites saved o200k']+=int(d[0]<0)
                sums['sites saved all three']+=int(max(d[j] for j in chosen)<0)
                sums['extra cost cl100k']+=int(d[1]>0)
        assert len(ds)==t['sites'] and list(map(max,zip(*ds)))==t['max_delta']
    print(sums,dist)
    write(D/'word-audit.json',dict(totals=dict(sums),changes=[(list(d),n) for d,n in dist.items()]))
    write(D/'wins.json',win)
    print(win)
    print("PASS: both CSV headers checked against all saved price rows")
if __name__=='__main__':run()
