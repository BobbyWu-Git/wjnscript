from r25_exact import *
from r17_pack import archived,q1,q2
from guard11 import batch
def material25(kind):
    path=V25/kind
    j=get(V24/kind/'freeze.json')['j']
    ms=j['messages'];_,d=entries()
    grid0=get(V25/'grid.json')[0]
    keys=grid0['keys'];shape=grid0['shape'];b=language(shape,keys,d)
    assert sha(b)==grid0['digest']
    packets=[signal(extract(body(m),d),shape,keys,body(m)) for m in ms]
    assert all(render(s,shape,keys,d)==body(m) for s,m in zip(packets,ms))
    return path,j,ms,b,packets
def live25(kind,live=False):
    p,j,ms,b,expected=material25(kind)
    tx=ask(p/'sender.json',q1(j,b),live)
    sent=tx['answer'][-1];lines=parse(sent,40);assert all(lines)
    wire=[(s+' '+literal(m)).rstrip() for s,m in zip(lines,ms)]
    rx=ask(p/'reader.json',q2(j,b,wire).replace("E, F, A meaning order","S T, F, A meaning order"),live)
    received=recover(wire,rx['answer'][-1])
    votes=fair(list(zip(ms,wire,received)),p/'grades',live)
    archived(j,p,wire,rx,votes,live)
    w=ct(sent);r=ct('\n'.join(wire))
    v=dict(name=kind,book=ct(b),w=w,r=r,total=list(map(sum,zip(w,r))),right=votes['right'],
           writer_errors=[i for i,(a,b) in enumerate(zip(expected,lines),1) if a!=b],
           reader_differences=[i for i,(a,b) in enumerate(zip(ms,received),1) if raw(a)!=b],bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(v,flush=True)
def verify_rows():
    # Independent reverse count. Enumerate every possible row-set by descending lexical DFS, using the unpruned edge list.
    forms={s for s in vocab() if len(s)==2 and s.isprintable() and s.strip()==s and not any(x.isnumeric() for x in s)}
    groups=defaultdict(set)
    for a,b in forms:groups[a].add(b)
    # Transpose the counting direction relative to r25_exact.
    cols=sorted(set.union(*groups.values()));left=sorted(k for k in groups if len(groups[k])>=20)
    masks=[sum(1<<i for i,c in enumerate(cols) if c in groups[k]) for k in left]
    bins=Counter()
    def descend(v,needed):
        if needed==1:
            for opt in v:bins[opt.bit_count()]+=1
            return
        for i in range(len(v)-needed+1):
            narrower=[u for x in v[i+1:] if (u:=v[i]&x).bit_count()>=20]
            if len(narrower)>=needed-1:descend(narrower,needed-1)
    descend(masks,20)
    result=sum(math.comb(n,20)*k for n,k in bins.items())
    assert result==get(V25/'exact.json')['total']
    write(V25/'reverse.json',dict(distribution=bins,count=result))
    print("reversed row count",result,bins)
if __name__=='__main__':
    if 'proof' in sys.argv:verify_rows()
    else:
        validate(False)
        save(V25/'book.txt',material25("composition")[3])
        batch(live25,[(k,'live' in sys.argv) for k in ('composition','challenge')],2)
