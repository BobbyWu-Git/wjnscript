"""One pre-existing public plan. The forecast, if shown, is NEVER counted as free."""
from r13_receipt import *
from r11_summary import client,item_cost
from r15_shared import P15
def job():
    j=get(P15/'private.json')
    assert len(j['messages'])==50
    for i,m in enumerate(j['messages']):
        assert m['text'].count('{{')==m['text'].count('}}')
    return j
def bill(tx,rx):
    c=Counter()
    for r in [tx,rx]:
        if r:c.update(client(r))
    return dict(c)
def standard(a,live=False):
    p=P15/a;j=job()
    tx=ask(p/'sender.json',compose(j,a),live)
    text=tx['answer'][-1]
    lines=parse(text,50)
    assert all(lines)
    wire=[(x+' '+literal(m)).rstrip() for x,m in zip(lines,j['messages'])]
    rx=ask(p/'reader.json',trained(j,wire),live)
    recv=recover(wire,rx['answer'][-1])
    report=fair(list(zip(j['messages'],wire,recv)),p/'grades',live)
    return archive(p,j,text,wire,recv,report,bill(tx,rx),live)
def archive(p,j,text,wire,recv,report,c,live):
    w=ct(text);r=ct('\n'.join(wire))
    out=dict(written=w,read=r,total=[x+y for x,y in zip(w,r)],right=report['right'],client=c)
    pack=dict(prior=j['prior'],records=[dict(source=raw(m),wire=t,received=v,notice=literal(m),right=report["judgments"][str(i)]["right"]) for i,(m,t,v) in enumerate(zip(j["messages"],wire,recv))])
    if live:
        write(p/'archive.json',pack);write(p/'score.json',out)
    else:
        assert get(p/'archive.json')==pack
        assert get(p/'score.json')==json.loads(json.dumps(out))
    print(p,out,flush=True)
    return out
if __name__=="__main__":
    from guard11 import batch
    validate(False)
    batch(standard,[(a,'live' in sys.argv) for a in ('normal','ultra')],2)
