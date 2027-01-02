"""Prune only the winning book. Keep source commands exactly aligned. Remove the literal-mode marker from the receiver."""
from r29_platform import *
from r27_summary import full
from r8_report import save
from counters import counts
Z=D/'r29'/'micro'
def no_worse(t,original):
    p,q=ct(t),ct(original)
    return all(x<=y for x,y in zip(p,q)) and any(x<y for x,y in zip(p,q))
def gain(m,s):
    phrase=prefixes.get(s)
    if phrase and m['prose'].startswith(phrase) and len(m['prose'])>len(phrase):
        a=m['prose'];b=s+a[len(phrase):]
        ending=' '+m['notice'] if m['notice'] else ''
        return no_worse(b+ending,a+ending)
    return False
def lean_book(symbols):
    return """First character replaces the exact opening words below plus one space. Otherwise copy the text unchanged, including all notices.
"""+'\n'.join(s+' '+p.rstrip() for s,p in prefixes.items() if s in symbols)+'\n'
def lean_send(j,b):
    return setup12(j).split('Within each dialogue')[0]+b+f"""Select one sign per private record. Use = for all other records. The service removes = and carries every remaining word. Return just {len(j['items'])} consecutive signs in order, no spaces or newlines.
"""+'\n'.join(m['prose'] for m in j['items'])
def lean_wire(j,s,symbols):
    marks=''.join(s.split())
    if len(marks)!=len(j['items']):return None
    out=[]
    for sign,m in zip(marks,j['items']):
        if sign in symbols and gain(m,sign):
            out.append(sign+m['reference'][len(prefixes[sign]):])
        else:out.append(m['reference'])
    return out
def lean_read(j,b,w):
    return setup12(j)+b+'Give one complete, exact English message per line. Restore only the listed opening signs. Copy all other words verbatim, including notices.\n'+'\n'.join(w)
def prepare():
    p=D/'r29';a=next(a for a in get_arms('r29') if a['id']=='record')
    ref=full('r29')[2]['record']
    cases=[];valid=Counter();all0=Counter();risky=0
    for i,j in enumerate(packets12('r29')):
        if key(j['items'][0]) not in ref:continue
        inp=text_of(get(pathof('r29',a,i)/'writer.json'));wire=deliver(j,inp,a)
        eligible=[]
        for m,s in zip(j['items'],''.join(inp.split())):
            all0[s]+=1
            if gain(m,s):valid[s]+=1
        cases.append(i)
    symbols=''.join(s for s in prefixes if valid[s])
    guide=lean_book(symbols)
    assert ct(guide)[0]<ct(get(p/'books/record.json'))[0]
    x=dict(pages=cases,received=all0,beneficial=valid,symbols=symbols,book=guide,price=ct(guide))
    write(Z/'candidate.json',x);print(x)
def key(m):return m['conv'],m['turn']
def verify(live=False):
    info=get(Z/'candidate.json');guide=info['book'];tasks=[]
    old=full('r29')[2]['record']
    def pair(i):
        j=packets12('r29')[i];p=Z/str(i)
        tx=local('r29','micro writer '+str(i),p/'writer.json',lean_send(j,guide),70)
        input0=text_of(tx)
        wire=lean_wire(j,input0,info['symbols'])
        if not wire:raise ValueError("framing")
        rx=local('r29','micro reader '+str(i),p/'reader.json',lean_read(j,guide,wire),70)
        parsed=parse(text_of(rx),len(wire))
        assert all(parsed)
        exact=sum(m['reference']==q for m,q in zip(j['items'],parsed))
        v=dict(page=i,w=ct(input0),r=ct('\n'.join(wire)),exact=exact,n=len(wire),bill=dict(client(tx)+client(rx)),signals=sum(q!=m['reference'] for q,m in zip(wire,j['items'])))
        write(p/'checked.json',v);print(v)
    if live:batch(pair,[(i,) for i in info['pages']],2)
    rows=[get(Z/str(i)/'checked.json') for i in info['pages']]
    before=[sum(x['both'][h] for x in old.values()) for h in range(4)]
    now=[sum(r['w'][h]+r['r'][h] for r in rows) for h in range(4)]
    keep=all(x<y for x,y in zip(now,before)) and all(v['n']==v['exact'] for v in rows)
    write(Z/'decision.json',dict(before=before,after=now,keep=keep,signals=sum(x['signals'] for x in rows),n=sum(x['n'] for x in rows)))
    print('keep',keep,before,now)
if __name__=="__main__":
    prepare()
    if 'live' in sys.argv:verify(True)
