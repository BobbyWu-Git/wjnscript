"""Continuous packed messages. Remove the boundary only between structurally decodable neighbors."""
from r25_pair import *
from r20_select import dataset,signal
import re
V26=root('r26')
linepat=re.compile(r'[^0-9\s~]{2}[0-9]+[^0-9\s~]{2}')
def stream(signs,guards,block):
    # A notice or an escape is its own visible line. Both sides know its position.
    output=[];acc=[]
    def flush():
        if acc:output.append(''.join(acc));acc.clear()
    for s,n in zip(signs,guards):
        if s.startswith('~') or n:
            flush();output.append((s+' '+n).rstrip());continue
        acc.append(s)
        if len(acc)>=block:flush()
    flush()
    return '\n'.join(output)
def separate(packet):
    out=[]
    for line in packet.split('\n'):
        if not line:raise ValueError("blank line")
        if line[0]=='~':
            out.append(line);continue
        at=0
        while at<len(line):
            m=linepat.match(line,at)
            if not m:raise ValueError("syntax")
            at=m.end();v=m[0]
            if line[at:at+1]==' ':
                if m.start()!=0:raise ValueError('notice inside run')
                v+=line[at:];at=len(line)
            out.append(v)
    return out
def protocol(book,block):
    return book+f"""For a stream, concatenate up to {block} packets per line without any spaces or separators. Every ordinary record always has exactly two non-digit characters, one run of digits, and two non-digit characters. The next packet starts immediately after those final two signs. No spaces inside or between packets. A whole literal escape or a packet carrying an attached operator notice stands on its own separate line. The reader splits, interprets in order, and returns exactly one English line per original record.
"""
def screening():
    data=dataset();j,d,ms,topics=data;g=[literal(m) for m in ms]
    rows=[]
    for result in get(V25/'grid.json'):
        shape=result['shape'];keys=result['keys']
        singles=[signal(t,shape,keys,body(m)) for m,t in zip(ms,topics)]
        for block in [1,2,3,4,5,6,8,10,12,16,20,40]:
            x=stream(singles,['']*40,block);y=stream(singles,g,block)
            assert separate(x)==singles
            assert separate(y)==[(s+' '+q).rstrip() for s,q in zip(singles,g)]
            w=ct(x);r=ct(y);full=[a+b for a,b in zip(w,r)]
            rows.append(dict(shape=shape,block=block,write=w,read=r,total=full,rank=[max(full),sum(full),block],keys=keys))
    rows.sort(key=lambda q:q['rank'])
    write(V26/'grid.json',rows)
    print(len(rows),rows[0])
    winners=[]
    for x in rows:
        if x['shape'] not in [v['shape'] for v in winners]:winners.append(x)
        if len(winners)==4:break
    # Crossover of positional mappings. Keep every bijection and compare grouped predictions.
    mixes=[]
    for l,r in itertools.combinations(winners,2):
        for bits in itertools.product(range(2),repeat=4):
            shape=l['shape'];keys={k:(l,r)[pick]['keys'][k] for k,pick in zip('STFA',bits)}
            codes=[signal(t,shape,keys,body(m)) for m,t in zip(ms,topics)]
            block=r['block'];w=ct(stream(codes,['']*40,block));v=ct(stream(codes,g,block))
            total=[x+y for x,y in zip(w,v)]
            mixes.append(dict(shape=shape,keys=keys,block=block,write=w,read=v,total=total,rank=[max(total),sum(total),block]))
    best=min(rows+mixes,key=lambda x:x['rank'])
    write(V26/'cross.json',mixes);write(V26/'best.json',best)
    save(V26/'book.txt',protocol(language(best['shape'],best['keys'],d),best['block']))
    print('best',best)
def live26(k,live=False):
    p=V26/k;j=get(V24/k/'freeze.json')['j'];ms=j["messages"]
    best=get(V26/'best.json');shape=best['shape'];keys=best['keys'];block=best['block']
    _,d=entries()
    b=protocol(language(shape,keys,d),block)
    assert b.strip()==(V26/'book.txt').read_text(encoding='utf8').strip()
    t1=b+"Encode these 40 entries into a tightly joined stream as specified. Operator sentences have already been removed and will be added by the service. Keep each escape line separate. Nothing except the signals.\n"+'\n'.join(body(m) for m in ms)
    tx=ask(p/'sender.json',t1,live)
    sent=tx['answer'][-1];ok=False
    expected=[signal(extract(body(m),d),shape,keys,body(m)) for m in ms]
    try:
        decoded=separate(sent)
        ok=len(decoded)==40
    except ValueError:decoded=[]
    # Only reframe, inserting notices, never restore an English meaning for the receiving agent.
    if not ok:
        broken=dict(framed=False,writer=ct(sent),number=len(decoded),bill=dict(client(tx)))
        if live:write(p/'broken.json',broken)
        print('broken',k,broken);return
    guards=[literal(m) for m in ms]
    packet=stream(decoded,guards,block)
    wire=separate(packet);assert len(wire)==40
    rx=ask(p/'reader.json',b+"Read the stream. Return the exact three sentences per packet in one line per original entry. Keep attached notices and escape text intact, removing the escape mark. Exactly 40 lines in order. No numbering, no other text.\n"+packet,live)
    observed=recover(wire,rx['answer'][-1])
    grade=fair(list(zip(ms,wire,observed)),p/'grades',live)
    archived(j,p,wire,rx,grade,live)
    w=ct(sent);r=ct(packet)
    v=dict(method=k,book=ct(b),framed=ok,write=w,read=r,total=[x+y for x,y in zip(w,r)],right=grade['right'],
           errors=[i for i,(x,y) in enumerate(zip(decoded,expected),1) if x!=y],read_diff=[i for i,(m,x) in enumerate(zip(ms,observed),1) if raw(m)!=x],bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(v)
if __name__=='__main__':
    validate(False)
    if 'screen' in sys.argv:screening()
    else:batch(live26,[(k,'live' in sys.argv) for k in ['composition','challenge']],2)
