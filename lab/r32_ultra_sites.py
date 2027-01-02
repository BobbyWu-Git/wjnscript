"""Diagnostic after the wave. Single-site costs on saved ultra text. No model and no assumption of semantic equivalence."""
from r32_trial import *
from guard11 import wait_room
from collections import Counter
if __name__=='__main__':
    wait_room()
    w=answer(get(D32/'arms/ultra/writer.json')).splitlines(keepends=True)
    ms=get(D32/'inputs.json')
    assert len(w)==len(ms)==62
    price=get(D32/'priced.json'); words=set(palette())
    trials=[];bucket=Counter(); seen=set()
    for j,(line,m) in enumerate(zip(w,ms),1):
        b=ct(line)
        for x in price:
            if not x['keep'] or x['word'] not in words:continue
            k=x['english']
            for a in re.finditer(r'(?<!\w)'+re.escape(k)+r'(?!\w)',line,re.I):
                if m['notice'] and a.start()>=line.index(m['notice']):continue
                p=line[:a.start()]
                if p.count(chr(96))%2:continue
                if a.group() in ['Acorn','Breeze','Comet']:continue
                suffix=line[a.end():]
                def delta(pre):
                    return [y-z for y,z in zip(ct(pre+x['word']+suffix),b)]
                d=delta(p)
                if x['source'] in ('Chinese','Japanese','Korean'):
                    dn=delta(p.rstrip(' '))
                    if max(dn[i] for i in (0,2,3))<=0:d=dn
                valid=max(d[i] for i in (0,2,3))<=0
                seen.add((j,a.start()))
                status='veto' if not valid else 'win' if d[0]<0 else 'tie'
                bucket[status]+=1
                trials.append([j,a.start(),a.group(),x['source'],x['word'],d,status])
    doc=dict(tested=len(trials),sites=len(seen),totals=dict(bucket),tested_rows=trials)
    print(len(trials),len(seen),bucket);print([r for r in trials if r[-1]=='win'][:14])
    write(D32/'ultra-sites.json',doc)
