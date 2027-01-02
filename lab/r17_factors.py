"""Eight factorizations of topic, state, evidence and continuation. No parser runs on the delivery path."""
from r17_pack import *
from collections import OrderedDict
import math,itertools
# Diagonal products expose both dimensions in small inventories.
parts={'chain':'ST F N A','subject-fact':'SF N T A','subject-action':'SA F N T','status-fact':'TF N S A','status-action':'TA S F N','fact-action':'FA N S T','two-roots':'ST N FA','cross':'SF N TA'}
def dimensions():
    S=['The '+t for t in wp.subjects]
    T=[x+'.' for x in wp.states]
    F=list(wp.facts.values());A=list(wp.nexts.values())
    # Productive expansion of independent meanings with temporal qualifiers.
    # Keep the case of ordinary English words intact.
    for when in ['as of today','as of yesterday','as of the last review','according to the initial report','according to the latest report','in the morning update','in the afternoon update']:
        T.extend([v+' '+when+'.' for v in wp.states])
    for when in ['Today','Yesterday','During the morning session','During the last review','After the first change','During the second attempt','During the third attempt']:
        for v in wp.facts.values():
            F.append(when+', '+(v if v.startswith(('I ','N ')) else v[0].lower()+v[1:]))
    return dict(S=S,T=T,F=F,A=A)
def table(n,g):
    d=dimensions()
    if g=='chain':raise ValueError('Use original chain')
    spec=parts[g].split()
    products=[x for x in spec if x!='N']
    sizes=[n-40,20,20] if len(products)==3 else [n-min(400,n//2),min(400,n//2)]
    assert sum(sizes)==n
    keys=list(wp.bank())+list('абвгдежзийклмнопрстуфхцчшщъыьэюяABCDEFGHJKLMNOPQRSTUV')
    result=OrderedDict();used=set()
    for ix,(name,w) in enumerate(zip(products,sizes)):
        if len(name)==1:
            signs={'S':'ABCDEFGHIJKLMNOPQRST','T':'0123456789uvwxyz←↑→↓','F':''.join(wp.facts),'A':''.join(wp.nexts)}[name]
            if name=='T':
                # Decimal amounts may adjoin T. Use capitals or a disjoint CJK set instead.
                signs='ABCDEFGHIJKLMNOPQRST' if 'S' not in products else ''.join(keys[0:20])
            if any(s in used for s in signs) or name=="T" and 'S' in products:
                signs=''.join(x for x in 'абвгдежзийклмнопрстуфхцчшщъыьэюя' if x not in used)[:20]
            values=[(x,) for x in d[name][:20]]
        else:
            keys=[s for s in keys if s not in used]
            signs=keys[:w]
            s,t=name
            # Distribute short compound books over the first twenty alternatives of the second dimension.
            values=[(d[s][i],d[t][j]) for i in range(len(d[s])) for j in range(20)]
            if w<400 and s!='S':
                values=[(d[s][i],d[t][(i+j)%20]) for j in range(20) for i in range(20)]
            values=values[:w]
        assert len(set(signs)-used)==w==len(values),(g,n,name,len(signs),w,len(values))
        result[name]=dict(zip(signs,values));used.update(signs)
    assert len(used)==n
    return result
def guide(n,g):
    data=table(n,g)
    return """Fictional communication exercise. Use no tools or outside information. Each message has four meaning pieces. S is the subject starting with The, T is its predicate ending with a period. F is a complete sentence of evidence with one numerical slot N. A is a complete follow-up sentence. Combine them in normal English as S space T space F space A, replacing N with the decimal digits. Each sign below supplies one or TWO pieces. A vertical bar separates their definitions. Preserve each piece exactly. The packet positions, in transmission order, are """+parts[g]+""". Each adjacent pair of letters in a position (e.g. SF) is a single compound sign, not two signs. N is always an explicit number. No spaces. If a piece or pair is absent, send ~ then the entire unchanged original. Extra operator notices follow after a space and always stay in full at the end.
"""+'\n'.join(f"{k} signs:\n"+'\n'.join(a+' '+' | '.join(v) for a,v in rows.items()) for k,rows in data.items())+'\n'
def read_native(s,n,g):
    if s.startswith('~'):return s[1:]
    data=table(n,g);results=[]
    def go(pieces,tail,vals):
        if not pieces:
            if not tail:results.append(" ".join([vals['S'],vals['T'],vals['F'].replace('N',vals['N']),vals['A']]))
            return
        head=pieces[0]
        if head=='N':
            m=re.match(r'\d+',tail)
            if m:go(pieces[1:],tail[m.end():],dict(vals,N=m[0]))
            return
        for size in (1,2,3):
            if size>len(tail):continue
            if tail[:size] in data[head]:
                go(pieces[1:],tail[size:],dict(vals,**dict(zip(head,data[head][tail[:size]]))))
    go(parts[g].split(),s,{})
    if len(results)!=1:raise ValueError("ambiguous or missing")
    return results[0]
def prepare():
    validate(False)
    costs={}
    for g in list(parts)[1:]:
        for n in SIZES17:
            q=guide(n,g);tab=table(n,g);p=code(n,g)
            assert all(ct(s)==(1,1,1,1) for v in tab.values() for s in v)
            for i in (0,7,19):
                x=''.join(str(i+2) if c=='N' else list(tab[c])[i] for c in parts[g].split())
                assert read_native(x,n,g)
            costs[p.name]=dict(book=ct(q),digest=sha(q))
    write(H17/'shapes.json',costs)
    print(len(costs),min(x["book"] for x in costs.values()),max(x["book"] for x in costs.values()))
def experiment(n,g,live=False):
    p=code(n,g);j=get(H17/'practice.json');assert j==practice()
    book=guide(n,g);ms=j['messages']
    assert get(H17/'shapes.json')[p.name]['digest']==sha(book)
    tx=ask(p/'sender.json',q1(j,book),live)
    written=tx['answer'][-1]
    lines=parse(written,len(ms));ok=all(lines)
    if not ok:lines=['~'+body(m) for m in ms]
    wire=[(l+' '+literal(m)).rstrip() for l,m in zip(lines,ms)]
    t2=q2(j,book,wire).replace('E, F, A meaning order','S T, F, A meaning order')
    rx=ask(p/'reader.json',t2,live)
    rec=recover(wire,rx['answer'][-1])
    z=fair(list(zip(ms,wire,rec)),p/"grades",live)
    doc=archived(j,p,wire,rx,z,live)
    status=[];emitted=[]
    for i,(m,l,r) in enumerate(zip(ms,lines,rec)):
        try:
            a=read_native(l,n,g)
            result='escaped' if l.startswith('~') else 'packed'
            if norm(a)!=norm(body(m)):result='wrong send'
        except ValueError:result='invalid'
        status.append(result)
        if result=='packed' and doc['records'][i]['right'] and norm(r)==norm(raw(m)):
            emitted.append([i+1,l,r,ct(l)])
    wr=ct(written);rr=ct('\n'.join(wire))
    total=[a+b for a,b in zip(wr,rr)]
    v=dict(size=n,grammar=g,written=wr,read=rr,total=total,right=z['right'],exact=emitted,framed=ok,source_status=status,book=ct(book),bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(n,g,total,z['right'],Counter(status),flush=True)
def execute(n,g):
    p=code(n,g)
    if (p/'score.json').exists() or (p/'unavailable.json').exists():return
    try:experiment(n,g,True)
    except (PermissionError,ConnectionError,ValueError) as e:
        if re.search("limit|quota|credit",str(e),re.I):raise
        write(p/'unavailable.json',dict(reason=type(e).__name__,sender=(p/'sender.json').exists(),reader=(p/'reader.json').exists()))
        print("withheld",n,g,type(e).__name__,flush=True)
if __name__=="__main__":
    from guard11 import batch
    if "prepare" in sys.argv:prepare()
    elif "live" in sys.argv:
        validate(False)
        batch(execute,[(n,g) for g in list(parts)[1:] for n in SIZES17],3)
