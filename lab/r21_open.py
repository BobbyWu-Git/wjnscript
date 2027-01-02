"""Unchanged 40 earlier open practice turns from the first four complete ten-message conversations.
No original conversation or sealed examples in the notation book.
"""
from r20_select import dataset,extract,render,signal,D20
from r17_pack import *
from r8_report import save
from collections import Counter
R=root('r21')
PAGES=[1,2,3,6]
def selected():
    jobs=[packets('practice')[i] for i in PAGES]
    assert all(len(j['messages'])==10 and j['page']==0 for j in jobs)
    return jobs
def packwide(a,live=False):
    groups=[];idx=[];writer=[];reader=[];allb=Counter();bodies=[]
    jobs=selected()
    existing=get(LAB/'v2/normal/result.json')['judgments']
    for p,j in zip(PAGES,jobs):
        tx,rx,z=exercise('practice',p,a,LAB)
        seq=recover(z['wire'],rx['answer'][-1])
        groups+=list(zip(j['messages'],z['wire'],seq))
        idx+=list(range(sum(len(x['messages']) for x in packets('practice')[:p]),sum(len(x['messages']) for x in packets('practice')[:p])+10))
        writer.append(ct(tx['answer'][-1]))
        reader.append(ct('\n'.join(z['wire'])))
        allb.update(client(tx));allb.update(client(rx))
    if a=='normal':
        score=dict(n=len(idx),right=sum(existing[str(i)]['right'] for i in idx),judgments={str(k):existing[str(i)] for k,i in enumerate(idx)})
    else:score=fair(groups,R/a/'grades',live)
    c=dict(right=score['right'],w=list(map(sum,zip(*writer))),r=list(map(sum,zip(*reader))),bill=dict(allb))
    c['total']=[w+r for w,r in zip(c['w'],c['r'])]
    print(a,c,flush=True)
    if live:write(R/a/'score.json',c)
    else:assert get(R/a/'score.json')==json.loads(json.dumps(c))
    return c
def surface():
    book=get(D20/'2/score.json')
    shape=book['shape'];keys=book['keys'];_,d,_,_=dataset()
    w=[];r=[];n=0;rows=[]
    for j in selected():
        text=[];wire=[]
        for m in j['messages']:
            t=extract(body(m),d)
            s=signal(t,shape,keys,body(m))
            assert render(s,shape,keys,d)==body(m)
            n+=int(t is not None)
            text.append(s);wire.append((s+' '+literal(m)).rstrip())
            rows.append(dict(kind=m['kind'],source=raw(m),signal=s,wire=wire[-1]))
        w.append(ct('\n'.join(text)));r.append(ct('\n'.join(wire)))
    W=list(map(sum,zip(*w)));V=list(map(sum,zip(*r)))
    z=dict(covered=n,write=W,read=V,total=[x+y for x,y in zip(W,V)],records=rows)
    write(R/'exact.json',z);print(n,W,V,z['total'])
    return z
if __name__=='__main__':
    validate(False);surface()
    for a in ('normal','ultra'):packwide(a,'live' in sys.argv)
