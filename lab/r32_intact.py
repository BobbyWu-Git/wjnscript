"""Post-wave sensitivity analysis with code literals preserved and excluded as replacement targets."""
from r32_price import *
from r32_plan import palette
from guard11 import wait_room
if __name__=='__main__':
    wait_room()
    chosen=[0,2,3];words=set(palette()); fs=[x['facts'] for x in get(D32/'inputs.json')]
    counts=Counter();diffs=[]
    for x in get(D32/'priced.json'):
        if not x['keep'] or x['word'] not in words:continue
        rx=re.compile(r'(?<!\w)'+re.escape(x['english'])+r'(?!\w)',re.I)
        n=0
        for i,s in enumerate(fs,1):
            for m in rx.finditer(s):
                if s[:m.start()].count(chr(96))%2:continue
                n+=1
                def change(a):return [v-w for v,w in zip(ct(a+x['word']+s[m.end():]),ct(s))]
                pre=s[:m.start()]
                d=change(pre)
                if x['source'] in ('Chinese','Japanese','Korean'):
                    dn=change(pre.rstrip(' '))
                    if max(dn[j] for j in chosen)<=0:d=dn
                counts['contexts']+=1
                counts['o200k shorter']+=int(d[0]<0)
                counts['o200k longer']+=int(d[0]>0)
                counts['all three shorter']+=int(max(d[j] for j in chosen)<0)
                counts['at least one newer longer']+=int(max(d[j] for j in chosen)>0)
                counts['cl100k longer']+=int(d[1]>0)
                if d[0]!=0 or max(d[j] for j in chosen)>0 or chr(96) in s:
                    diffs.append([i,x['english'],x['word'],d])
        assert n==x['sites']
    print(counts)
    print([r for r in diffs if r[1] in ['between','for']])
    write(D32/'intact.json',dict(counts=dict(counts),sites=diffs))
