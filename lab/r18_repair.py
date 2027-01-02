"""Respond to actual feedback without changing the numerical checker."""
from r18_decimal import *
def revised(live=False):
    failed=get(D/'digits/archive.json')['records']
    damage=Counter()
    for m in failed:
        if not m['right']:
            assert m['source']==m['received']
            damage[re.search(r'\d([:/])\d',m['wire'])[1]]+=1
    assert damage==Counter({':':2,'/':2})
    pool=get(P18/'proposals/pool.json')
    new={}
    for pos in [17,19]:
        candidates=[]
        for origin,phrase in pool['F'+str(pos)].items():
            for ch in phrase.replace("N",""):
                if ch.isalpha() and ct(ch)==(1,1,1,1) and ch not in wp.facts and ch not in new.values():
                    paid=ct('427'+ch+'21')
                    candidates.append((max(paid),sum(paid),origin,ch))
        # Break actual ties by recognizability of a root in the proposed term.
        for x in candidates:
            if x[3] in '記分' and x[:2]==min(candidates)[:2]:
                new[list(wp.facts)[pos]]=x[3];break
    assert len(new)==2
    before=wp.facts
    wp.facts={new.get(k,k):v for k,v in before.items()}
    p=P18/'repair'
    j,d,ms,t=dataset();L=legend('digits')
    if live:write(p/'chosen.json',dict(new=new,book=sha(L),pair='digits'))
    else:assert get(p/'chosen.json')==dict(new=new,book=sha(L),pair='digits')
    tx=ask(p/'sender.json',q1(j,L),live)
    sent=tx['answer'][-1];lines=parse(sent,40)
    assert all(lines)
    wire=[(v+' '+literal(m)).rstrip() for v,m in zip(lines,ms)]
    rx=ask(p/'reader.json',q2(j,L,wire).replace("E, F, A meaning order","S T, F, A meaning order"),live)
    read=recover(wire,rx['answer'][-1])
    z=fair(list(zip(ms,wire,read)),p/'grades',live)
    archived(j,p,wire,rx,z,live)
    w=ct(sent);r=ct('\n'.join(wire))
    exact=[l==make_packet('digits',q,body(m)) for q,l,m in zip(t,lines,ms)]
    results=dict(book=ct(L),write=w,read=r,total=[x+y for x,y in zip(w,r)],right=z['right'],sent_exact=sum(exact),read_exact=sum(a==raw(m) for a,m in zip(read,ms)),bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',results)
    else:assert get(p/'score.json')==json.loads(json.dumps(results))
    print(new,results)
    wp.facts=before
if __name__=='__main__':
    from guard11 import batch
    validate(False)
    if sys.argv[1]=='letters':trial('letters',True)
    else:revised('live' in sys.argv)
