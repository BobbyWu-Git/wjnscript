"""Which receiver assumptions can replace actual clauses? Use blind predictions from the same established plan."""
from r15_trial import *
import itertools, math
from collections import Counter
from r8_report import save
def words(txt):return re.findall(r"\w+(?:['’.-]\w+)*|[^\s\w]",txt)
def stem(w):
    t=w.casefold()
    return re.sub(r'(?<=\w{4})(s|ed|ing)$','',t)
def pieces(s):
    return [v.strip() for v in re.split(r"(?<=[.!?;])\s+|(?<=,)\s+(?=but |so |and |then |which |because )",s) if v.strip()]
def core(s):return [stem(w) for w in words(s) if re.match(r'\w',w)]
def features(text):
    a=core(text)
    flags=['ask','causal','contrast','order','location','time','status','owner','limit','purpose','relative','material','pair','edit','measure','conditional']
    pats=[r'\?',r'\b(because|so|thus|due)\b',r'\b(but|yet|though|except|instead)\b',r'\b(before|after|then|first|second|last|next|until)\b',
        r'\b(beside|above|under|along|left|right|behind|opposite|front|back|near)\b',r'\b(today|yesterday|tomorrow|day|morning|night)\b',
        r"\b(have|has|finished|complete|done|still|remains|now|already)\b",r"\b(i|we|our|mine|your|you|layout|cutting)\b",
        r"\b(no|not|none|only|at least|at most|nothing|never)\b",r"\b(to|for|so that)\b",r"\b(further|less|more|than|extra|same|longer|shorter|larger|smaller)\b",r"\b(card|paper|glue|strip|grey|blue|gsm|stone)\b",
        r"\b(both|all|each|either|other|neither|together|apart)\b",r'\x60|=',r'\d',r'\b(if|unless|when|until|while|once)\b']
    z={x for x,p in zip(flags,pats) if re.search(p,text,re.I)}
    return a,z
def proposed(s,plan,guess,before):
    a,z=features(s)
    alltext={"specific prediction":guess,"day plan":plan,"preceding actual turn":before,"plan and prediction":plan+' '+guess}
    out={}
    def present(x,t):return set(x).issubset(set(core(t)))
    for name,ref in alltext.items():
        b,w=features(ref)
        out[name]=not (Counter(a)-Counter(b)) and z<=w
    b,w=features(guess)
    out["content stems"]=bool(content(s)) and content(s)<=content(guess)
    out["confirmed subject"]=a[:3]==b[:3]
    out["identical consequence"]=a[-4:]==b[-4:]
    out["same named objects"]=bool(re.findall('[A-Z][a-z]+',s[1:])) and all(t in guess for t in re.findall('[A-Z][a-z]+',s[1:]))
    for f in ['ask','causal','contrast','order','location','time','status','owner','limit','purpose','relative','material','pair','edit','measure','conditional']:
        out["inherit "+f]=f in z and f in w and bool(content(s)&content(guess))
    assert len(out)==24
    return out
def analyze():
    j=job();ms=j['messages'];blind=get(P15/'public.json')
    plan=parse(blind["prior"],10);guesses=blind['guess']
    tx=get(P15/'ultra/sender.json')['answer'][-1]
    U=parse(tx,50);G=[literal(m) for m in ms]
    u=get(P15/'ultra/score.json')['total']
    sites=[]
    for i,s in enumerate(U):
        for v in pieces(s):
            ps=proposed(v,plan[i//5],guesses[i],U[i-1] if i else '')
            # Frozen numeric and code gate requires literals on the wire even if both know them.
            sites.append((i,v,{name for name,yes in ps.items() if yes and not number(v) and chr(96) not in v}))
    def calc(names):
        kept=[[] for _ in U];delcount=0;orphans=0;lost=set()
        for i,v,links in sites:
            if links & set(names):
                delcount+=1
                # Loss indicator, not a grade. Did any nontrivial word stem disappear from ALL shared evidence?
                if content(v)-content(plan[i//5]+' '+guesses[i]+' '+(U[i-1] if i else '')):
                    orphans+=1;lost.add(i)
            else:kept[i].append(v)
        strings=[' '.join(v) or '.' for v in kept]
        w=ct('\n'.join(strings))
        r=ct('\n'.join((s+" "+a).rstrip() for s,a in zip(strings,G)))
        both=[a+b for a,b in zip(w,r)]
        return dict(name=' + '.join(names),removed=delcount,orphans=orphans,hurt=len(lost),w=w,r=r,total=both,ratio=max(x/y for x,y in zip(both,u)))
    score=lambda d:d['ratio']+2*d['hurt']/50
    singles=sorted([calc([k]) for k in ps],key=score)
    mixes=sorted([calc(ns) for ns in itertools.combinations([v['name'] for v in singles[:4]],2)],key=score)
    guessfee=ct(get(P15/'design/forecast.json')["answer"])
    data=dict(ultra=u,clauses=len(sites),guess=guessfee,plan=ct(blind['prior']),single=singles,mixes=mixes,union=calc(list(ps)),control=calc([]))
    assert list(u)==data['control']['total'],(u,data["control"])
    write(P15/'predictors.json',data)
    print("best",singles[0],"mix",mixes[0],"union",data['union']['total'],"draft",guessfee)
    return data
if __name__=="__main__":analyze()
