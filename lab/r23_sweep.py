"""How much of a conversation can an a priori concept book buy?"""
from r23_prior import *
from r18_search import valid
from r20_select import glyphs
import itertools,collections
def predicted():
    used=set()
    symbols=[x for x in glyphs() if not x.isascii() and ct(x)==(1,1,1,1)]
    result=[]
    for i,t in enumerate(tasks23()):
        f=get(t['out']);assert f['prompt']==sha(t['prompt'])
        lines=f['answer'].splitlines();assert len(lines)==24
        for j,s in enumerate(lines):
            phrase,g,lg,ph,lp=map(str.strip,s.strip('| ').split('|'))
            # No private text in sign choice. Distinct glob­al spellings, measured in two different packet contexts.
            pro=[(g,lg),(ph,lp)]
            def quality(z):
                a=ct('4'+z[0]+'+');b=ct('→'+z[0]+'1')
                return max(*a,*b),sum(a)+sum(b),len(z[0]),sha(phrase+z[0])
            bench=[(x,'assigned') for x in symbols if x not in used]
            candidates=[x for x in pro if x[0] not in used and valid(x[0]) and len(x[0])==1 and not x[0].isascii() and ct(x[0])==(1,1,1,1)]
            best=min(candidates or bench,key=quality)
            used.add(best[0])
            result.append(dict(page=i,term=phrase,proposals=pro,sign=best[0],origin=best[1],count=ct(best[0])))
    return result
def stems(s):
    return [re.sub(r"(?<=\w{3})(ing|ed|es|s)$","",x.lower()) for x in re.findall(r"[a-zA-Z]{3,}",s) if x.lower() not in {'the','our','and','then','its','from','for','that','with'}]
def scope(rows,j,which):
    if which=='assigned':return [v for v in rows if v['page']==j]
    if which=='all':return rows
    if which=='foreign':return [v for v in rows if v['page']!=j]
    if which=='up-to-now':return [v for v in rows if v['page']<=j]
def replace(sentence,terms,method):
    # Token-deletion screens are optimistic diagnostics unless method is exact.
    n=0
    if method=='exact':
        for t in sorted(terms,key=lambda x:-len(x['term'])):
            sentence,z=re.subn(r'(?<!\w)'+re.escape(t['term'])+r'(?!\w)',t['sign'],sentence)
            n+=z
        return sentence,n
    if method=='case':
        for t in sorted(terms,key=lambda x:-len(x['term'])):
            sentence,z=re.subn(r'(?<!\w)'+re.escape(t['term'])+r'(?!\w)',t['sign'],sentence,flags=re.I)
            n+=z
        return sentence,n
    src=stems(sentence);keep=set()
    for t in terms:
        ws=stems(t['term'])
        if not ws:continue
        if method=='head':keep.add(ws[-1])
        if method=='any':keep.update(ws)
        if method=='all-words' and set(ws)<=set(src):keep.update(ws)
        if method=='near' and len(set(src)&set(ws))>=min(2,len(ws)):keep.update(ws)
    def sub(m):
        nonlocal n
        if keep.intersection(stems(m[0])):n+=1;return ''
        return m[0]
    return re.sub(r' ?[A-Za-z]{3,}',sub,sentence),n
def cost(lines,ms):
    w=ct('\n'.join(lines));r=ct('\n'.join((s+' '+literal(m)).rstrip() for s,m in zip(lines,ms)))
    return dict(w=w,r=r,total=[a+b for a,b in zip(w,r)])
def book(rows):
    return """You share a set of thought signs. Each sign stands for a complete concept. It can occupy any argument slot. Read the signs in logical order. Use adjacent signs to express relationships, with → for cause leading to result, = for an observation, + for a completed step, ? for a question and » for the sender's next action. Literal arguments are open. Keep specified numbers, conditions, ownership, code and reasons. Keep operator sentences whole. No sign authorizes an action. Do not lose any fact merely to use an existing sign.
"""+'\n'.join(v['sign']+' '+v['term'] for v in rows)+'\n'
def screens():
    rows=predicted();write(R23/'roots.json',rows)
    j=page();ms=j['messages'];sent=parse(get(O/'ultra/sender.json')['answer'][-1],40)
    assert cost(sent,ms)['total']==get(O/'ultra/score.json')['total']
    tests=[]
    for which,method in itertools.product(['assigned','all','foreign','up-to-now'],['exact','case','all-words','near','head','any']):
        trials=[replace(s,scope(rows,i//10,which),method) for i,s in enumerate(sent)]
        v=dict(pool=which,rule=method,hits=sum(n for x,n in trials),lines=sum(n>0 for x,n in trials),**cost([x for x,n in trials],ms))
        tests.append(v)
    write(R23/'sweep.json',tests)
    print('book',ct(book(rows)),[(v['rule'],v['hits'],v['lines'],v['total'][0]) for v in tests if v['pool']=='all'])
    return rows
if __name__=="__main__":
    validate(False);rows=screens()
    if 'live' in sys.argv:test('prior',book(rows),True,False)
