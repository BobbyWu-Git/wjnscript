"""Post-freeze reporting only. Competing cells always use the same surviving messages."""
from r30_final import *
from r27_summary import full,stats
from r8_report import save
import itertools,statistics
P=D/'r30'
A=['normal','ultra','winner']
def common():
    doc,arms,g=full('r30')
    match=sorted(set.intersection(*(set(g[a]) for a in A)))
    return doc,g,match
def sums(g,a,keys):
    ss=[g[a][k] for k in keys]
    w=[sum(t['write'][h] for t in ss) for h in range(4)]
    r=[sum(t['read'][h] for t in ss) for h in range(4)]
    total=list(map(sum,zip(w,r)))
    return dict(write=w,read=r,total=total,correct=sum(x['verdict']=='Y' for x in ss),exact=sum(x['exact'] for x in ss),n=len(ss),unknown=sum(x['verdict']=='?' for x in ss))
def bill(g,a,keys):
    b=Counter()
    for k in keys:b.update(g[a][k]['bill'])
    return b
def joined():
    z,g,match=common()
    if not match:raise ValueError('no comparable outcomes')
    frames={a:sums(g,a,match) for a in A}
    billing={a:bill(g,a,match) for a in A}
    pages=sorted({g['winner'][k]['page'] for k in match})
    j=packets12('r30')
    # The direct-quote counterfactual pays every existing source word, without a second writer.
    plain=[sum(ct('\n'.join(m['reference'] for m in j[i]['items']))[h] for i in pages) for h in range(4)]
    # Price the original author's emission too if it was not sunk before this exchange.
    altered=[];marks={};modes=Counter()
    for i in pages:
        a=text_of(get(P/'arms'/'winner'/str(i)/'writer.json'))
        signs=''.join(a.split())
        assert len(signs)==len(j[i]['items'])
        for letter,m in zip(signs,j[i]['items']):
            k=m['conv'],m['turn']
            marks[k]=letter
            d=g['winner'][k]
            if d['wire']!=d['reference']:
                modes['packed']+=1;altered.append(k)
                assert letter in chosen()['symbols']
                assert prefixes[letter]+d['wire'][1:]==d['reference']
            elif letter=='=':modes['literal']+=1
            else:modes['unchanged']+=1
            assert d['notice'] in d['wire']
    ratios=[x/y for x,y in zip(frames['winner']['total'],frames['ultra']['total'])]
    lines=['| Kind | n | Normal | Ultra | WJNscript | Right N / U / W | Client tokens N / U / W |',
           '|---|---:|---:|---:|---:|---|---|']
    kindrows=[]
    for k in TYPES+['All']:
        subset=[i for i in match if k=='All' or g['winner'][i]['kind']==k]
        counts=[sums(g,a,subset) for a in A]
        kindrows.append(dict(kind=k,n=len(subset),totals=counts))
        t=' | '.join(f"{d['total'][0]:,}" for d in counts)
        acc=' / '.join(str(d['correct']) for d in counts)
        whole=' / '.join(f"{billing[a]['cli']:,}" for a in A) if k=='All' else 'shared'
        lines.append(f'| {k} | {len(subset)} | {t} | {acc} | {whole} |')
    save(P/'BY-KIND.md','\n'.join(lines))
    # First exact packed examples in order. Fill any remaining slots with the first exact literal cases.
    good=[k for k in match if g['winner'][k]['exact'] and g['winner'][k]['verdict']=='Y']
    shown=([k for k in good if k in altered]+[k for k in good if k not in altered])[:10]
    def md(t):return t.replace('|','&#124;')
    lines=['| Talk.turn | Sender | What reached the reader | Exact English readback |','|---|---|---|---|']
    for k in shown:
        x=g['winner'][k]
        lines.append(f'| {k[0]+1}.{k[1]} | {chr(96)+marks[k]+chr(96)} | {md(x["wire"])} | {md(x["received"])} |')
    save(P/'TEN.md','\n'.join(lines))
    data=dict(matched=len(match),pages=pages,bykind=kindrows,selected=frames,billing=billing,plain=plain,modes=modes,ratio=ratios,examples=shown)
    write(P/'comparison.json',data)
    print('matched',len(match),'signals',modes,'plain',plain,'ratios',ratios)
    for a in A:print(a,frames[a],dict(billing[a]))
    # Capture measured costs of unfinished requests separately from comparable work.
    missing={};clients={}
    for cell in get_arms('r30'):
        a=cell['id'];c=Counter();miss=[]
        for i in range(len(j)):
            for role in ['writer','reader']:
                p=pathof('r30',cell,i)/(role+'.json')
                if p.exists() and 'usage' in get(p):c.update(client(get(p)))
                else:miss.append([i,role])
        clients[a]=dict(c);missing[a]=miss
    write(P/'all-client.json',dict(successful=clients,missing=missing))
    rows=['| Arm | Writer | Reader | o200k | cl100k | Qwen | DeepSeek | Worst four | Worst three | Right | Exact |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for a in A:
        v=frames[a];t=v['total']
        rows.append('| '+' | '.join(map(str,[a,v['write'][0],v['read'][0],*t,max(t),max(t[0],t[2],t[3]),v['correct'],v['exact']]))+' |')
    rows+=['','| Arm | Requests | Input | Cached subset | Output | Reasoning subset | Total | Est. credits | Seconds summed |','|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for a in A:
        b=billing[a]
        rows.append(f'|{a}|{b["wakes"]}|{b["input"]:,}|{b["cached"]:,}|{b["output"]:,}|{b["thinking"]:,}|{b["cli"]:,}|{b["credits"]:.3f}|{b["seconds"]:.1f}|')
    save(P/'BILL.md','\n'.join(rows))
    return data
if __name__=="__main__":joined()
