"""No base language. Price individually readable sign pairs on every maker."""
from r18_search import *
from guard11 import wait_room
import r18_matrix
D20=root("r20")
def glyphs():
    result=set()
    for b in tiktoken.get_encoding("o200k_base")._mergeable_ranks:
        try:x=b.decode()
        except UnicodeDecodeError:continue
        if len(x)!=1 or not valid(x) or x.isnumeric() or x in "|~\\{}<>[]"+chr(96):continue
        if ud.normalize('NFC',x)!=x:continue
        z=ct(x)
        if z[0]==z[2]==z[3]==1:result.add(x)
    return sorted(result)
def preferences():
    pool=get(P18/'proposals/pool.json')
    pref={}
    for k,words in pool.items():
        dic={}
        for ln,s in words.items():
            root=s.replace('N','').strip('- ')
            for ch in root:
                if not ch.isalpha():continue
                item=(min(2,len(root)-1),ln,s)
                if ch not in dic or item<dic[ch]:dic[ch]=item
        pref[k]=dic
    for i,s in enumerate(wp.facts):pref['F'+str(i)][s]=(0,'operator',s)
    return pref
def trace(keys,prefs):
    return {c+str(i):dict(sign=x,script=script(x),proposal=prefs[c+str(i)].get(x),tokens=ct(x)) for c,col in keys.items() for i,x in enumerate(col)}
def evaluate(data,keys,shape):
    j,d,ms,topics=data
    signals=[signal(t,shape,keys,body(m)) for t,m in zip(topics,ms)]
    assert all(render(s,shape,keys,d)==body(m) for s,m in zip(signals,ms))
    w=ct('\n'.join(signals));r=ct('\n'.join((s+' '+literal(m)).rstrip() for s,m in zip(signals,ms)))
    b=language(shape,keys,d)
    return dict(shape=shape,keys=keys,write=w,read=r,total=[x+y for x,y in zip(w,r)],book=ct(b),digest=sha(b))
def search(gen,prev=None):
    wait_room()
    data=dataset();j,d,ms,topics=data
    pref=preferences()
    makers=[0,2,3] if gen==2 else [0,1,2,3]
    pool=[x for x in glyphs() if all(ct(x)[i]==1 for i in makers)]
    print('eligible',len(pool),flush=True)
    banned={c:set() for c in d}
    if prev:
        for miss in prev['missed']:
            for c,x in miss.items():banned[c].add(x)
    keys={};freq=Counter(c+str(t[c]) for t in topics if t for c in d)
    def evidence(c,i,ch):return pref[c+str(i)].get(ch,(3,'',''))[0]
    def tie(c,i,ch):
        q=ct(ch+' '+d[c][i])
        return evidence(c,i,ch),max(q[m] for m in makers),sum(q[m] for m in makers),sha(c+str(i)+ch)
    for c,col in d.items():
        selected=['']*len(col)
        for i in sorted(range(len(col)),key=lambda i:-freq[c+str(i)]):
            choices=[ch for ch in pool if ch not in selected and ch not in banned[c]]
            if prev and prev['keys'][c][i] in choices:selected[i]=prev['keys'][c][i]
            else:
                fav=[ch for ch in choices if ch in pref[c+str(i)]]
                selected[i]=min(fav or choices,key=lambda ch:tie(c,i,ch))
        keys[c]=''.join(selected)
    def rank(v):return max(v['total'][i] for i in makers),sum(v['total'][i] for i in makers),max(v['book'][i] for i in makers)
    def grid(keys):
        a=[evaluate(data,keys,''.join(p[:2])+'N'+''.join(p[2:])) for p in itertools.permutations("STFA")]
        return sorted(a,key=rank)
    first=grid(keys);shape=first[0]['shape'];keys=first[0]['keys'].copy()
    if gen:
        # Score every eligible scalar at every active coordinate, taking the actual adjacent partner into account.
        for sweep in range(2):
            for c in (shape[:2]+shape[3:])[::(1 if not sweep else -1)]:
                wait_room()
                for i in sorted(range(len(d[c])),key=lambda i:-freq[c+str(i)]):
                    local=[t for t in topics if t and t[c]==i]
                    if not local:continue
                    slot=shape.index(c)
                    left=slot in (1,4)
                    other=shape[slot-1 if left else slot+1]
                    ctx=Counter(keys[other][t[other]] for t in local)
                    old=keys[c][i]
                    def loss(ch):
                        vec=[0,0,0,0]
                        for peer,weight in ctx.items():
                            paircost=ct(peer+ch if left else ch+peer)
                            for k in makers:vec[k]+=paircost[k]*weight
                        return max(vec),sum(vec),int(ch!=old),evidence(c,i,ch)
                    choices=[x for x in pool if (x==old or x not in keys[c]) and x not in banned[c]]
                    winner=min(choices,key=loss)
                    keys[c]=keys[c][:i]+winner+keys[c][i+1:]
            trial=grid(keys);shape=trial[0]['shape'];keys=trial[0]['keys'].copy()
    rows=grid(keys)
    out=D20/str(gen)
    write(out/'grid.json',rows)
    write(out/'signs.json',trace(keys,pref))
    save(out/'book.txt',language(rows[0]['shape'],keys,d))
    print(gen,rows[0]['shape'],rows[0]['total'],rows[0]['book'],flush=True)
def direct(g,live=False):
    was=r18_matrix.P18
    try:
        r18_matrix.P18=D20
        return r18_matrix.attempt(g,live)
    finally:r18_matrix.P18=was
if __name__=="__main__":
    validate(False)
    v=None
    for gen in range(3):
        if 'live' in sys.argv and not (D20/str(gen)/'grid.json').exists():search(gen,v)
        v=direct(gen,'live' in sys.argv)
