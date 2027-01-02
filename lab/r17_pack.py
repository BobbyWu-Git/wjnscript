"""Practice kill test. Two fresh desks per cell, no intermediate English decoder. Frozen practice grading."""
from r13_receipt import *
from r11_summary import client,item_cost
import wjnpacked as wp
import zlib
H17=root("r17")
SIZES17=(200,800,3000)
def practice():
    topics=list(wp.bank());rng=random.Random(1917)
    e=[0]+[rng.randrange(20)+20*((i*3)%8) for i in range(1,36)]+[216,1743]
    f=list(wp.facts)*2;z=list(wp.nexts)*2
    rng.shuffle(f);rng.shuffle(z)
    notes={6:'The exact reason is still unknown.',13:'Do not replace the original.',23:'Only the lead may approve the change.',32:'I cannot confirm the cause yet.'}
    rows=[]
    for i,idx in enumerate(e):
        event=topics[idx];stat=f[i] if i else '+';a=z[i] if i else 'a'
        n=str(rng.randint(2,24)) if i else '3'
        phrase=wp.sentence(event,stat,n,a)
        rows.append(dict(num=i+1,kind='composed' if i<36 else 'extension',text=phrase+(" {{"+notes[i]+"}}" if i in notes else "")))
    rows.extend([dict(num=39,kind="open",text="I changed the plotter setting to "+chr(96)+"scale=1.0"+chr(96)+" after exporting the base at 1:76. Check the corners before trimming."),
                 dict(num=40,kind="open",text="Did the silver lining catch on the third pass or only after cue 47? {{The camera view is inconclusive.}}")])
    return dict(prior="Independent invented workshop messages, one per line.",messages=rows)
def freeze():
    validate(False);j=practice()
    for n in SIZES17:
        b=wp.lex(n);assert len(b)+40==n
        assert all(ct(x)==(1,1,1,1) for x in list(b)+list(wp.facts)+list(wp.nexts))
        for g in wp.family:
            assert len(set(wp.fields(g)))==4
            for k in b:
                w=wp.emit(k,'+','3','a',g)
                assert wp.parse(w,g,b)==wp.sentence(k,'+','3','a',b)
        print(n,ct(wp.guide(b,'chain')))
        write(H17/f'book{n}.json',dict(events=b,evidence=wp.facts,action=wp.nexts))
    write(H17/"practice.json",j)
    print("frozen",len(j["messages"]),sha(json.dumps(j)))
def code(n,g):return H17/(str(n)+'-'+g)
def readbook(n):
    d=get(H17/f'book{n}.json')
    assert d['events']==wp.lex(n) and d['evidence']==wp.facts and d['action']==wp.nexts
    return d['events']
def q1(j,book):
    return book+"""You are the writer. Encode the following 40 entries. One packed signal per line. Use the signs whenever the exact meaning exists. Keep all decimal digits. The other desk receives only your signals plus any operator notices copied separately by a service. No spaces between signs, no line numbering, no commentary. Exactly 40 lines.
"""+'\n'.join(body(m) for m in j['messages'])
def q2(j,book,wire):
    return book+"""You are the listener. Read these 40 lines yourself. Give the exact full English wording by joining the three sentences in E, F, A meaning order. Substitute just the digits. Never paraphrase. Keep any trailing operator notices as additional sentences. Copy ~ escapes in full without the ~. Return exactly 40 unnumbered nonempty lines, no commentary.
"""+'\n'.join(wire)
def archived(j,folder,wire,rx,grade,live):
    recv=recover(wire,rx['answer'][-1])
    doc=dict(prior=j["prior"],records=[dict(source=raw(m),notice=literal(m),wire=v,received=t,right=grade["judgments"][str(i)]["right"]) for i,(m,v,t) in enumerate(zip(j['messages'],wire,recv))])
    if live:write(folder/'archive.json',doc)
    else:assert get(folder/'archive.json')==doc
    return doc
def measure(n,g,live=False,check=True):
    j=get(H17/'practice.json');assert practice()==j
    p=code(n,g);ms=j['messages']
    standard=n==0
    book=wp.guide(readbook(n),g) if not standard else ""
    t1=compose(j,g) if standard else q1(j,book)
    tx=ask(p/'sender.json',t1,live)
    send=tx["answer"][-1]
    lines=parse(send,len(ms));ok=all(lines)
    if not ok:lines=['~'+body(m) for m in ms]
    wire=[(l+' '+literal(m)).rstrip() for l,m in zip(lines,ms)]
    t2=trained(j,wire) if standard else q2(j,book,wire)
    rx=ask(p/'reader.json',t2,live)
    # No expansion took place between the two independent calls.
    rec=recover(wire,rx["answer"][-1])
    z=fair(list(zip(ms,wire,rec)),p/"grades",live)
    doc=archived(j,p,wire,rx,z,live)
    status=[];emitted=[]
    for i,(m,l,r) in enumerate(zip(ms,lines,rec)):
        if standard:status.append('standard');continue
        try:
            a=l[1:] if l.startswith('~') else wp.parse(l,g,readbook(n))
            result='escaped' if l.startswith('~') else 'packed'
            if norm(a)!=norm(body(m)):result='wrong send'
        except ValueError:result='invalid'
        status.append(result)
        if result=='packed' and doc['records'][i]['right'] and norm(r)==norm(raw(m)):
            emitted.append([i+1,l,r,ct(l)])
    def dues():return client(tx)+client(rx)
    wr=ct(send);rr=ct('\n'.join(wire))
    b=ct(book)
    total=[a+b for a,b in zip(wr,rr)]
    v=dict(size=n,grammar=g,written=wr,read=rr,total=total,right=z['right'],exact=emitted,framed=ok,source_status=status,book=b,bill=dict(dues()))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(n,g,"wrote",wr,"read",rr,"right",z['right'],"exact packed",len(emitted),Counter(status),"client",v["bill"]['cli'],flush=True)
    return v
if __name__=="__main__":
    if 'freeze' in sys.argv:freeze()
    else:
        validate(False)
        if sys.argv[1]=='start':
            from guard11 import batch
            batch(measure,[(200,"chain",True),(0,"normal",True),(0,"ultra",True)],3)
        else:measure(int(sys.argv[1]),sys.argv[2],'live' in sys.argv)
