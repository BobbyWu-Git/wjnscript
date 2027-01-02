"""Matched tests of decimal composition, lookup, and words. The actual quantity is always separate."""
from r18_matrix import *
from r8_report import save
D=P18/'decimal'
methods=('digits','glyph','words','letters')
wordkeys=[['bug','cue','page','glaze','train','lens','water','audio','curtain','map'],
          ['fixed','ready','revised','failed','same','done','active','replaced','review','missing'],
          ['review','repeat','send','confirm','compare','record','check','explain','disagree','ask']]
masks=['','>','<','=']
def legend(mode):
    j,d=entries()
    if mode=='glyph':
        blocks="The core is one sign. The three columns it represents are S, T, A, in that order. Use the alternate T or A column when specified by the prefix.\n"
        blocks+='\n'.join(f'{s} {d["S"][i//100]} | {d["T"][i//10%10]} | {d["A"][i%10]}' for i,s in enumerate(list(wp.bank())[:1000]))+'\n'
        blocks+="Alternate T and A, by corresponding default wording:\n"
        for k in 'TA':blocks+='\n'.join(d[k][i]+' => '+d[k][i+10] for i in range(10))+'\n'
    else:
        blocks={"digits":"The core is three decimal digits STA. Preserve leading zeros. The three digits are separate slots, not one quantity.",
                "letters":"The core is three letters STA. Read them as separate signs.",
                "words":"The core is three words S T A separated by single spaces."}[mode]+"\n"
        for i,k in enumerate("STA"):
            keys=keys_for(mode,i)
            blocks+=k+(' default | alternate' if k!='S' else '')+'\n'
            blocks+='\n'.join(keys[q]+' '+d[k][q]+(' | '+d[k][10+q] if k!='S' else '') for q in range(10))+'\n'
    return """Fictional message reading exercise. No tools, web or actions. A line is optional prefix followed by core followed by an evidence sign F followed by its actual number N. No gaps except between words of a word core. Prefix > selects alternate T alone, < alternate A alone, = both alternates. No prefix uses both defaults. Even with alternates the core sign uses the default index. Every English message in order is the subject S, predicate T, evidence sentence F with N replaced by its decimal number, then the follow-up sentence A. Keep exact wording. Any line outside this book uses ~ and the full original text. Additional operator sentences after a space stay in full.
"""+blocks+"F evidence:\n"+wp.compact_book(wp.facts)+"\n"
def keys_for(mode,j):
    return {"digits":'0123456789',"letters":'abcdefghij',"words":wordkeys[j]}[mode]
def make_packet(mode,v,s):
    if v is None:return '~'+s
    a,b,c=[v[k] for k in 'STA'];flag=masks[b//10+2*(c//10)]
    ix=100*a+10*(b%10)+c%10
    if mode=='glyph':chunk=list(wp.bank())[ix]
    else:chunk=(' ' if mode=='words' else '').join(keys_for(mode,j)[int(v)] for j,v in enumerate(f'{ix:03}'))
    return flag+chunk+list(wp.facts)[v['F']]+v['N']
def decode(mode,line,d):
    if line.startswith('~'):return line[1:]
    if not line:raise ValueError()
    mask=masks.index(line[0]) if line[0] in masks else 0
    core=line[int(mask>0):]
    m=re.fullmatch(r'(.+)([^0-9])([0-9]+)',core)
    if not m:raise ValueError()
    body0,f,n=m.groups()
    if mode=='glyph':
        z=list(wp.bank()).index(body0)
        if z>=1000:raise ValueError()
        a,b,c=map(int,f'{z:03}')
    else:
        t=body0.split(' ') if mode=='words' else list(body0)
        if len(t)!=3:raise ValueError()
        a,b,c=[keys_for(mode,i).index(k) for i,k in enumerate(t)]
    return ' '.join((d['S'][a],d['T'][b+10*(mask%2)],wp.facts[f].replace('N',n),d['A'][c+10*(mask//2)]))
def freeze():
    validate(False)
    j,d,ms,t=dataset()
    digits=Counter(ct(f'{n:03}') for n in range(1000))
    print(digits)
    v={}
    for mode in methods:
        y=[make_packet(mode,u,body(m)) for m,u in zip(ms,t)]
        assert all(decode(mode,s,d)==body(m) for s,m in zip(y,ms))
        seen=set()
        for a,b,c in itertools.product(range(10),range(20),range(20)):
            data=dict(S=a,T=b,A=c,F=0,N='31')
            s=make_packet(mode,data,'')
            assert decode(mode,s,d)==' '.join([d['S'][a],d['T'][b],d['F'][0].replace('N','31'),d['A'][c]])
            seen.add(s)
        assert len(seen)==4000
        v[mode]=dict(book=ct(legend(mode)),hash=sha(legend(mode)),price=ct('\n'.join(y)),exact=y)
        print(mode,v[mode]['price'],v[mode]['book'])
    write(D/'fixed.json',v)
def trial(mode,live=False):
    j,d,ms,t=dataset();p=D/mode
    frozen=get(D/'fixed.json')[mode]
    L=legend(mode);assert frozen['hash']==sha(L)
    tx=ask(p/'sender.json',q1(j,L),live)
    sent=tx['answer'][-1];lines=parse(sent,40)
    framed=all(lines)
    if not framed:lines=['~'+body(m) for m in ms]
    wire=[(v+' '+literal(m)).rstrip() for v,m in zip(lines,ms)]
    rx=ask(p/'reader.json',q2(j,L,wire).replace("E, F, A meaning order","S T, F, A meaning order"),live)
    read=recover(wire,rx['answer'][-1])
    z=fair(list(zip(ms,wire,read)),p/'grades',live)
    a=archived(j,p,wire,rx,z,live)
    wrong=[];malformed=[];rxerr=[];aliases=[];proper=0
    for i,(m,line,v,x) in enumerate(zip(ms,lines,t,read),1):
        try:r=decode(mode,line,d)
        except (ValueError,IndexError,KeyError):
            malformed.append(i);continue
        if r!=body(m):wrong.append(i)
        if v and line.startswith('~'):aliases.append(i)
        if norm(x)!=norm((r+' '+literal(m)).rstrip()):rxerr.append(i)
        if v and not line.startswith('~') and a['records'][i-1]['right'] and r==body(m):proper+=1
    w=ct(sent);r=ct('\n'.join(wire))
    res=dict(mode=mode,book=ct(L),write=w,read=r,total=[x+y for x,y in zip(w,r)],framed=framed,right=z['right'],matched=proper,bad=wrong,invalid=malformed,extra_escape=aliases,read_diff=rxerr,bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',res)
    else:assert get(p/'score.json')==json.loads(json.dumps(res))
    print(mode,res,flush=True)
if __name__=="__main__":
    from guard11 import batch
    if sys.argv[1]=="freeze":freeze()
    else:
        validate(False)
        batch(trial,[(m,'live' in sys.argv) for m in methods],2)
