import r5_read as a,r5b_read as b
from pathlib import Path
labels={
'f1.9':'prose', 'f2.1':'measurement','f2.7':'measurement','f2.10':'measurement','f2.12':'prose',
'f4.2':'measurement','f4.5':'measurement','f4.13':'scope',
'f5.3':'scope','f5.4':'measurement','f5.7':'measurement','f5.9':'measurement','f5.14':'measurement',
'f6.5':'measurement','f6.7':'measurement','f7.1':'scope',
'f8.4':'measurement','f8.8':'prose','f8.12':'scope',
'f9.4':'revision','f9.7':'revision','f9.14':'measurement','f9.19':'revision',
'f10.3':'prose','f10.9':'measurement','f10.17':'measurement'}
from collections import Counter
table=[];totals=Counter()
for P in [a,b]:
 arm=P.ARMS[-1]
 for i in range(1,11):
    d=P.source(i); v=P.excerpt(i); x=P.judge(i); ans=P.rows(i)[1]
    for j,q in enumerate(P.keys(i)):
        losers=[m for m in P.MODELS if x[m]['full'][j] and not x[m][arm][j]]
        if losers:
            missing=[]
            for k in q['steps']:
                s=d['steps'][k-1]
                for name,t in [('o',s['output']),('n',s['note']),('r',(s.get('report') or {}).get('insert',''))]:
                    if any(l.strip() and l.strip() not in v for l in t.splitlines()):missing.append(str(k)+name)
            tag=arm[0]+str(i)+'.'+str(j+1)
            label=labels.get(tag, "measurement" if i!=9 else "missing reply" if j==9 else "shift")
            totals[label]+=len(losers)
            table.append(dict(case=tag,cause=label,question=q['q'],key=q['answer'],reason=q['why'],incomplete_sources=missing,
                    replies={m:{k:(ans[m,k]+[''])[j] for k in P.ARMS} for m in losers}))
assert sum(totals.values())==71
print(totals)
a.put(Path("round6/losses.json"),a.encode(table))
