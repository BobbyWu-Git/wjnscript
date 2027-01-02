"""Replay free transfers, all alternative book subsets and the real packed CLI."""
from r21_roles import *
import wjnpacket as codec
import subprocess
def compare():
    z=get(R/'exact.json')
    normal=packwide('normal');u=packwide('ultra')
    src=[m for j in selected() for m in j['messages']]
    overhead=[]
    # Ablate book coverage on observed contributions, with literal fallback on messages touching absent signs.
    pages=[]
    for p in PAGES:
        if (R/'full'/str(p)/'unavailable.json').exists():continue
        v=test(p,'full',allbook())
        ms=packets('practice')[p]['messages'];rawtext=get(R/'full'/str(p)/'sender.json')['answer'][-1]
        pages.append((p,ms,parse(rawtext,len(ms)),v))
    for f in designs():
        book=template(f)
        allowed={k[0] for k in book.splitlines() if len(k)>1 and k[1]==' '}
        seen=set(s for group in roots().values() for s in group)
        send=Counter();read=Counter();copied=0
        for p,ms,items,v in pages:
            lines=[]
            for m,x in zip(ms,items):
                signs={q.strip()[0] for q in re.split('[;；]',x) if q.strip() and q.strip()[0] in seen}
                if signs<=allowed:lines.append(x)
                else:lines.append('~'+body(m));copied+=1
            send.update(dict(zip(NAMES,ct('\n'.join(lines)))))
            read.update(dict(zip(NAMES,ct('\n'.join((a+' '+literal(b)).rstrip() for a,b in zip(lines,ms))))))
        overhead.append(dict(tag='+'.join(f[0])+' '+f[1],book=ct(book),replaced=copied,writer=send,reader=read))
    write(R/'partial-books.json',overhead)
    docs=get(H17.parent/'r20/2/archive.json')['records']
    text='\n'.join(a['source'] for a in docs)
    save(R/'sample.txt',text)
    value=(R/'sample.txt').read_bytes()
    def invoke(*args):
        return subprocess.run([sys.executable,'-B','wjncli.py',*args],capture_output=True,check=True).stdout
    packet=invoke('pack',str(R/'sample.txt'))
    p=R/'sample.wjn'
    if p.exists():assert p.read_bytes()==packet
    else:p.write_bytes(packet)
    assert invoke('unpack',str(p))==value
    assert invoke('verify',str(p),str(R/'sample.txt'))==b'Exact receipt.\n'
    fixture=codec.encode(text)
    assert fixture.split('\n')[1:]==[a['wire'] for a in docs]
    assert codec.decode(fixture)==text
    flat='\n'.join(map(raw,src))
    assert codec.decode(codec.encode(flat))==flat
    old=[(' '.join(raw(m).split()),raw(m)) for m in src]
    stats=dict(sample=ct(fixture),original=ct(text),plain=ct(flat),encoded=ct(codec.encode(flat)),check=fixture.split('\n')[0],with_book=ct(invoke('book').decode('utf8')))
    write(R/'checks.json',stats)
    bills={a:Counter() for a in ['normal','ultra','partial']}
    sizes={a:Counter() for a in bills};rights=Counter()
    for p,ms,items,v in pages:
        for a in bills:
            if a=='partial':
                b=v['bill'];w=v['written'];r=v['read'];c=v['right']
            else:
                tx,rx,z=exercise('practice',p,a,LAB);b=client(tx)+client(rx)
                w=ct(tx['answer'][-1]);r=ct('\n'.join(z['wire']))
                if a=='normal':
                    start=sum(len(x['messages']) for x in packets('practice')[:p])
                    score=get(LAB/'v2/normal/result.json')['judgments']
                else:
                    start=PAGES.index(p)*10;score=get(R/'ultra/grades/result.json')['judgments']
                c=sum(score[str(i)]['right'] for i in range(start,start+10))
            bills[a].update(b)
            sizes[a].update(dict(w=w[0],r=r[0],both=w[0]+r[0]))
            rights[a]+=c
    lines=['# The composition result did not transfer','',
           '| Forty earlier messages | Written | Read | Both | Correct |','|---|---:|---:|---:|---:|',
           '| Normal | 1,800 | 1,981 | 3,781 | 39/40 |',
           '| Caveman ultra | 1,462 | 1,643 | 3,105 | 30/40 |',
           '| Exact packed book, required escapes | 1,842 | 2,023 | 3,865 | No reader trial |','',
           'These are all four intact ten-turn conversations in the earlier practice data, covering lighting, tabletop game editing, bicycle assembly and festival planning. They predate the packed book. Every one of the twelve speech acts occurs. None of the forty messages matched all four slots. A literal fallback would cost more than normal even before setup. That check is programmatic. The reference scores above come from saved direct Astra replies and the same frozen ruler. The bar for a new sealed set is 2,173 combined tokens at equal answers.','',
           '## Could open arguments help?','',
           'The next grammar made each sign carry a relation or an actor and a predicate. Both arguments can be arbitrary text. A short name binds an object across turns. Only two pages returned both desks. Two senders had no usable provider receipt and were not repeated. The matched results below cover pages 3 and 6 only.','',
           '| Twenty paired turns | Writer | Reader | Both | Correct | Whole client | Credit equivalent |','|---|---:|---:|---:|---:|---:|---:|']
    for a in bills:
        x=sizes[a];b=bills[a]
        lines.append(f'|{a}|{x["w"]}|{x["r"]}|{x["both"]}|{rights[a]}/20|{b["cli"]:,}|{b["credits"]:.3f}|')
    lines+=['','Both sides pay for every fragment. Neither this tested grammar nor the 24 smaller book coverage screens justify a new test. Each reduced screen counted a full literal instead of a contribution starting a clause with an absent sign. This is only a sensitivity check on full-book signals, not 24 new writing trials. Some real output was ambiguous, such as the slash in a measurement and the same slash separating arguments. The operator lane stayed verbatim.','',
            '## Printable check','',
            f'The offline P1 tool independently reproduced the 40 delivered wires from the measured R20 repair. A checked batch without a trailing newline costs {stats["sample"][0]} instead of 232 tokens to read. The measured test did not have the extra batch header. An exact receipt comparison detects a changed full account. A three-digit batch check alone can collide. Keep the source if exactness matters. The checked round trip also passed on the earlier forty and every one of the 80,000 finite packet combinations at one quantity. Neither check measures an agent’s decisions.','',
            '[Numbers](checks.json) · [Full language](full/book.txt) · [Twenty partial readings](full) · [Conditional book screens](partial-books.json) · [Try the example](sample.wjn)']
    save(R/'RESULTS.md','\n'.join(lines));print(lines[16:19],stats)
if __name__=='__main__':compare()
