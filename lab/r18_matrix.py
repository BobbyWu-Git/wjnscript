"""Compress the BOOK by learning the two factors of each compound sign.
Practice only. Score all 24 ordered pairings, with actual adjacent counters.
"""
from r17_factors import *
import random,string
P18=root('r18')
def entries():
    j=get(H17/'practice.json')
    d=dimensions();d['S']=[d['S'][i] for i in [0,1,2,3,4,5,6,7,10,87]]
    idx=wp.subjects.index('gallery map')
    d['S'][-1]='The '+wp.subjects[idx]
    for x in 'TFA':d[x]=d[x][:20]
    return j,d
def extract(line,d):
    vals={}
    for head in 'ST':
        for i,item in enumerate(d[head]):
            if line.startswith(item+' '):
                vals[head]=i;line=line[len(item)+1:];break
        else:return None
    for i,item in enumerate(d['F']):
        m=re.match(re.escape(item).replace('N',r'(\d+)')+' ',line)
        if m:
            vals['F']=i;vals['N']=m[1];line=line[m.end():];break
    else:return None
    if line not in d['A']:return None
    vals['A']=d['A'].index(line)
    return vals
def render(s,shape,keys,d):
    if s.startswith('~'):return s[1:]
    m=re.fullmatch(r'([^\d\s])([^\d\s])(\d+)([^\d\s])([^\d\s])',s)
    if not m:raise ValueError("invalid frame")
    pieces=dict(zip(shape,m.groups()))
    z={key:d[key][keys[key].index(pieces[key])] for key in 'STFA'}
    return " ".join([z['S'],z['T'],z['F'].replace('N',pieces['N']),z['A']])
def language(shape,keys,d):
    names={'S':'subject','T':'predicate','F':'evidence','A':'next action'}
    # Position-specific sign tables. No giant cross-product enumeration.
    return """Fictional messages only. No tools. Every packet is exactly """+shape+""" without spaces. Each letter in that pattern names a position with its OWN alphabet. N is one decimal number, all other positions are single characters. Two characters before N and two after. Always interpret in English order S T F A, separated by spaces, inserting digits N into F. Keep words and punctuation exactly. If any part is outside the book use ~ and the complete unchanged original. Operator notices after a space always stay in full.
"""+'\n'.join(k+' '+names[k]+':\n'+'\n'.join(a+' '+v for a,v in zip(keys[k],d[k])) for k in 'STFA')+'\n'
def dataset():
    j,d=entries();ms=j['messages'];facts=[extract(body(m),d) for m in ms]
    assert sum(bool(t) for t in facts)==38
    return j,d,ms,facts
def signal(data,shape,keys,x):
    return ''.join(data[c] if c=='N' else keys[c][data[c]] for c in shape) if data else '~'+x
def vocab():
    return {json.loads(s)[0] for s in Path('round9/finite/alphabet.jsonl').read_text(encoding='utf8').splitlines()}
def make(g=0,teacher=None):
    j,d,ms,topics=dataset()
    bank=vocab()
    # Discrete feedback. A sign from an actual erroneous packet is retired for the child in that position.
    avoid={c:set() for c in d}
    if teacher:
        for t in teacher['missed']:
            for c,sign in t.items():avoid[c].add(sign)
    choices=list(string.ascii_lowercase+string.ascii_uppercase+'修审改失同完用换查无过复後是异待比置回需+−=×↑↓→★πσ中^%#@?!:*/абвгдежзийклмнопрсту')
    choices=[x for x in choices if x in bank]
    fees={(x,y):int(x+y not in bank) for x in choices for y in choices}
    # Cost only on the actual adjacent pair. Most frequent pieces get priority.
    def pair(left,right,seed):
        weights=Counter((t[left],t[right]) for t in topics if t)
        rng=random.Random(seed)
        pools={x:[v for v in choices if v not in avoid[x]] for x in (left,right)}
        code={x:rng.sample(pools[x],len(d[x])) for x in pools}
        if g==0:
            code={k:list(string.ascii_uppercase[:len(d[k])]) for k in code}
        elif teacher:
            for k in code:
                for i,x in enumerate(teacher['keys'][k]):
                    if x in pools[k] and x not in code[k]:code[k][i]=x
        def cost():return sum(w*fees[code[left][i],code[right][j]] for (i,j),w in weights.items())
        best=cost()
        if g:
            for k in range(16):
                for col in rng.sample([left,right],2):
                    for i in rng.sample(range(len(code[col])),len(code[col])):
                        old=code[col][i];available=[old]+[x for x in pools[col] if x not in code[col]]
                        rng.shuffle(available)
                        def loss(x):
                            code[col][i]=x
                            return (cost(),int(not x.isascii()),int(x!=old))
                        new=min(available,key=loss)
                        code[col][i]=new
                if cost()==0:break
        return {k:''.join(v) for k,v in code.items()}
    rows=[];families={}
    for terms in itertools.permutations('STFA'):
        shape=''.join(terms[:2])+'N'+''.join(terms[2:])
        keys={}
        for a,b in [terms[:2],terms[2:]]:
            if (a,b) not in families:families[a,b]=pair(a,b,101*g+17*ord(a)+ord(b))
            keys.update(families[a,b])
        signals=[signal(t,shape,keys,body(m)) for t,m in zip(topics,ms)]
        for s,m in zip(signals,ms):assert render(s,shape,keys,d)==body(m)
        w=ct('\n'.join(signals));r=ct('\n'.join((s+' '+literal(m)).rstrip() for s,m in zip(signals,ms)))
        book=language(shape,keys,d);b=ct(book)
        both=[a+c for a,c in zip(w,r)]
        rows.append(dict(shape=shape,keys=keys,write=w,read=r,total=both,book=b,score=max(x+y/5 for x,y in zip(both,b)),digest=sha(book)))
    rows.sort(key=lambda q:(q['score'],q['total'][0],q['shape']))
    return rows
def screen(g=0,teacher=None):
    rows=make(g,teacher)
    write(P18/str(g)/'grid.json',rows)
    print(g,rows[0])
def attempt(g,live=False):
    p=P18/str(g)
    j,d,ms,topics=dataset();best=get(p/'grid.json')[0];shape=best['shape'];keys=best['keys']
    book=language(shape,keys,d);assert sha(book)==best['digest']
    prompt=q1(j,book)
    tx=ask(p/'sender.json',prompt,live)
    sent=tx['answer'][-1];lines=parse(sent,40)
    assert all(lines)
    wire=[(v+' '+literal(m)).rstrip() for v,m in zip(lines,ms)]
    prompt=q2(j,book,wire).replace("E, F, A meaning order","S T, F, A meaning order")
    rx=ask(p/'reader.json',prompt,live)
    read=recover(wire,rx['answer'][-1])
    z=fair(list(zip(ms,wire,read)),p/'grades',live)
    a=archived(j,p,wire,rx,z,live)
    wrong=[];bad=[];signals=0
    for i,(m,l,t) in enumerate(zip(ms,lines,topics)):
        try:correct=render(l,shape,keys,d)==body(m)
        except ValueError:correct=False
        if not correct:bad.append(i+1)
        if t and (not correct or not a['records'][i]['right'] or l.startswith('~')):
            wrong.append({c:keys[c][t[c]] for c in 'STFA'})
        if correct and not l.startswith('~') and a['records'][i]['right']:signals+=1
    w=ct(sent);r=ct('\n'.join(wire))
    data=dict(keys=keys,shape=shape,book=ct(book),write=w,read=r,total=[x+y for x,y in zip(w,r)],right=z['right'],missed=wrong,bad=bad,matched=signals,bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',data)
    else:assert get(p/'score.json')==json.loads(json.dumps(data))
    print('measured',g,data)
    return data
if __name__=="__main__":
    validate(False)
    if sys.argv[1]=='screen':screen()
    else:
        for g in range(3):
            if g and 'live' in sys.argv:screen(g,v)
            v=attempt(g,'live' in sys.argv)
