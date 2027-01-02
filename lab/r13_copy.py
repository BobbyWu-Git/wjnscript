"""New mechanisms only. No replacement lists or deletion grid."""
from r13_practice import *
from difflib import SequenceMatcher
from collections import Counter
from itertools import product
import io,csv
def actual():
    j=conversation();ultra,_,log=controls("ultra")
    text=ultra["answer"][-1];u=parse(text,50)
    guards=[literal(m) for m in j["messages"]]
    assert all(u)
    assert [(s+" "+g).rstrip() for s,g in zip(u,guards)]==log["wire"]
    f=controls("guess")
    prediction=parse(f['answer'][-1],50)
    assert all(prediction)
    return u,guards,prediction
def joined(u,g):return "\n".join((s+" "+a).rstrip() for s,a in zip(u,g))
def total(a,b):return [sum(p) for p in zip(ct(a),ct(b))]
def patch(src,dst,unit,minimum):
    def parts(x):
        if unit=='char':return list(x)
        if unit=='word':return re.findall(r"\s+|\w+|[^\w\s]",x)
        return re.findall(r"\s*\S+|\s+$",x)
    a=parts(src);b=parts(dst)
    assert ''.join(a)==src and ''.join(b)==dst
    tape=[];end=0
    for i,j,n in SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        if n<minimum:continue
        if j>end:tape.append(''.join(b[end:j]))
        tape.append((i,n));end=j+n
    if end<len(b):tape.append(''.join(b[end:]))
    def render(v):return v.replace("~","~~") if type(v)==str else "~%d,%d~"%v
    enc="".join(render(z) for z in tape)
    out=re.sub(r"~~|~(\d+),(\d+)~",lambda m:'~' if m[0]=='~~' else ''.join(a[int(m[1]):int(m[1])+int(m[2])]),enc)
    assert out==dst
    return enc,len([v for v in tape if type(v)==tuple])
def predict():
    u,g,guesses=actual();base=total("\n".join(u),joined(u,g));results=[]
    guess_cost=ct("\n".join(guesses))
    # A complete guess can be private to the sending endpoint if software applies the correction there.
    # The reader must then pay the whole unfolded body.
    for unit,low in [("char",1),("char",4),("char",8),("word",1),("word",3),("chunk",1),("chunk",2),("chunk",3)]:
        spans=[patch(x,y,unit,low) for x,y in zip(guesses,u)]
        enc='\n'.join(x for x,k in spans)
        writers=ct(enc);reads=ct(joined(u,g));both=[a+b for a,b in zip(writers,reads)]
        whole=[a+b for a,b in zip(both,guess_cost)]
        results.append(dict(method=unit+str(low),native_write=writers,read=reads,both=both,with_forecast=whole,
                            receiver_guess_if_sent=guess_cost,spans=sum(k for x,k in spans),edits=enc.splitlines()))
    return dict(base=base,guess=guess_cost,rows=results)
def match(s,k):
    return re.compile(r"(?<!\w)"+re.escape(k)+r"(?!\w)")
def candidates(u,n):
    c=Counter()
    for s in u:
        for part in re.split(r'`[^`]*`',s)[::1]:
            w=list(re.finditer(r"[a-zA-Z]+(?:-[a-zA-Z]+)*",part))
            for i in range(len(w)-n+1):
                span=part[w[i].start():w[i+n-1].end()]
                if re.fullmatch("[A-Za-z -]+",span):c[span]+=1
    return [(name,count) for name,count in c.items() if count>=2 and len(name)>=4]
def bind(u,g,n,lifetime):
    # Names are introduced inline at first reference. Only exact same-case phrases qualify.
    y=list(u);keys=[]
    bank=[a for a in 'XYZQJVKWRGFHUN' if not any(match(s,a).search(s) for s in u)]
    current=total("\n".join(y),joined(y,g))
    # Choose names by actual cost, keeping both authority and unit spellings in the original definition.
    terms=candidates(u,n)
    for term,count in sorted(terms,key=lambda a:-(len(a[0])*a[1])):
        if not bank:break
        symbol=bank[0];rx=match("",term)
        changes=[];z=[]
        for ix,s in enumerate(y):
            def sub(m):
                if not changes or changes[-1][0]!=ix//lifetime:
                    changes.append((ix//lifetime,symbol))
                    return symbol+"="+term+";"
                return symbol
            z.append(rx.sub(sub,s))
        if not changes:continue
        trial=total("\n".join(z),joined(z,g))
        if all(x<old for x,old in zip(trial,current)):
            keys.append((symbol,term));y=z;current=trial;bank.pop(0)
    # Decode from the transmitted definitions alone, clearing the dictionary on schedule.
    def expand(z):
        d={};out=[]
        for i,s in enumerate(z):
            if i%lifetime==0:d={}
            def first(m):d[m[1]]=m[2];return m[1]
            for token,term in keys:
                lead=token+"="+term+";"
                if lead in s:
                    d[token]=term;s=s.replace(lead,token)
            for token in reversed(list(d)):s=match("",token).sub(lambda _:d[token],s)
            out.append(s)
        return out
    assert expand(y)==u
    return dict(method=f"{n} words, reset {lifetime}",symbols=keys,wire=y,write=ct("\n".join(y)),read=ct(joined(y,g)),native=current,
                sender_unchanged=total("\n".join(u),joined(y,g)))
def measure():
    x=predict();u,g,_=actual()
    y=[bind(u,g,k,n) for k,n in product((1,2,3,4),(10,50))]
    write(P/'guess-grid.json',x);write(P/'name-grid.json',y)
    print(x['base'],x['guess'])
    for v in x['rows']:print(v['method'],v['native_write'][0],v['read'][0],v['both'][0],v['spans'])
    for v in y:print(v["method"],v["native"][0],v["sender_unchanged"][0],len(v['symbols']))
if __name__=="__main__":measure()
