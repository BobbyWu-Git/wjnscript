"""One application of a proved fixed-slot construction plus a separate stress test.
The reader never receives an English expansion before reading.
"""
from r24_factor import *
from r17_pack import archived,q1,q2
from guard11 import batch
def prepared():
    champ=get(V24/'grid.json')[0]
    j,d,ms,topics=dataset()
    legend=language(champ['shape'],champ['keys'],d)
    literal="Exception for each two-letter side of N: transmit af instead of mh and aj instead of wv. On receipt af means mh and aj means wv. No other changes.\n"
    return champ,legend+literal
def encode(t,shape,keys,rules):
    s=signal(t,shape,keys,'')
    return rules.get(s[:2],s[:2])+s[2:-2]+rules.get(s[-2:],s[-2:])
def restore(s,shape,keys,d,rules):
    if s.startswith('~'):return s[1:]
    back={v:k for k,v in rules.items()}
    t=back.get(s[:2],s[:2])+s[2:-2]+back.get(s[-2:],s[-2:])
    r=render(t,shape,keys,d)
    if encode(extract(r,d),shape,keys,rules)!=s:raise ValueError("not canonical")
    return r
def cases(which):
    j,d,ms,topics=dataset()
    if which=='composition':return j,d,topics
    rng=random.Random(24107)
    t=get(V24/'grid.json')[0]
    k=t['keys'];topics=[]
    # Include each exceptional pair and adjacent ordinary signs at several digit lengths.
    for i in range(40):
        z={c:rng.randrange(len(d[c])) for c in 'STFA'}
        if i<20:
            code=['mh','wv','ma','wa','wh'][i%5]
            z['F']=k['F'].index(code[0]);z['T']=k['T'].index(code[1])
        z['N']=str([0,7,10,42,99,100,427,993,999,211][(i*7+i//5)%10])
        topics.append(z)
    messages=[]
    for idx,z in enumerate(topics):
        text=' '.join(d[c][z[c]].replace('N',z['N']) if c=='F' else d[c][z[c]] for c in 'STFA')
        messages.append(dict(num=idx+1,text=text,kind='challenge'))
    return dict(prior=j['prior'],messages=messages),d,topics
def freeze24():
    validate(False)
    t,guide=prepared()
    for k in ('composition','challenge'):
        j,d,ts=cases(k)
        rules=get(V24/'rect.json')['repair']
        packets=[encode(q,t['shape'],t['keys'],rules) if q else '~'+body(m) for q,m in zip(ts,j['messages'])]
        for s,m in zip(packets,j['messages']):
            assert restore(s,t['shape'],t['keys'],d,rules)==body(m)
        write(V24/k/'freeze.json',dict(guide=sha(guide),j=j,packets=packets,counts=ct('\n'.join(packets))))
        print(k,ct(guide),ct('\n'.join(packets)),packets[:5])
    save(V24/'book.txt',guide)
def trial24(k,live=False):
    t,guide=prepared();p=V24/k
    j,d,ts=cases(k);ms=j['messages']
    f=get(p/'freeze.json')
    assert f['guide']==sha(guide) and f['j']==j
    tx=ask(p/'sender.json',q1(j,guide),live)
    s=tx['answer'][-1];lines=parse(s,40);assert all(lines)
    wire=[(n+' '+literal(m)).rstrip() for n,m in zip(lines,ms)]
    rx=ask(p/'reader.json',q2(j,guide,wire).replace('E, F, A meaning order','S T, F, A meaning order'),live)
    read=recover(wire,rx['answer'][-1])
    grades=fair(list(zip(ms,wire,read)),p/'grades',live)
    a=archived(j,p,wire,rx,grades,live)
    w=ct(s);r=ct('\n'.join(wire))
    wrong=[i for i,(wanted,got) in enumerate(zip(f['packets'],lines),1) if wanted!=got]
    rr=[i for i,(m,got) in enumerate(zip(ms,read),1) if raw(m)!=got]
    v=dict(name=k,book=ct(guide),w=w,r=r,total=list(map(sum,zip(w,r))),right=grades['right'],writer_errors=wrong,reader_differences=rr,bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(v)
if __name__=='__main__':
    if 'freeze' in sys.argv:freeze24()
    else:batch(trial24,[(k,'live' in sys.argv) for k in ('composition','challenge')],2)
