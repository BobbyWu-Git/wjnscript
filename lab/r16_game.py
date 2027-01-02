"""Cultural transmission game. Inheritance consists only of real successful exchanges and actual misreadings.
Receivers never see an answer key or alternative transmission of the same message in a batch.
"""
from r15_framing import *
from r13_copy import actual
from r8_report import save
import itertools,math
H=root('r16')
problems=[
"convey a role without a field","signal who changes course","bind a reason to a result","maintain an open question",
"preserve a past commitment","communicate an exception to a default","distinguish a group from its members","carry a correction across shifts",
"share one object among many acts","preserve spatial order","carry a joint action","prevent a false cause",
"recover direction of comparison","cross an ambiguity in tense","separate a hypothesis from a decision","retain ownership after a contrast",
"compress an entire scene together","reuse a prior without quoting","enable a precise reply","explain two time points in one move",
"protect against an obsolete assumption","share scale across measurements","preserve edits as executable facts","keep different kinds of counts separate"]
def corpus():
    cases=[]
    for i,j in enumerate(packets('practice')):
        p=LAB/f'{i:02}-ultra'
        if not (p/'log.json').exists():continue
        u=parse(get(p/'sender.json')['answer'][-1],len(j['messages']))
        for m,v in zip(j['messages'],u):
            if v and body(m)!='.' and ct(v)[0]>=16:cases.append(dict(known=j['prior'],source=body(m),guard=literal(m),u=v,kind=m['kind']))
    random.Random(416).shuffle(cases)
    assert len(cases)>=54,len(cases)
    return cases
def points(src,v,t):
    a=src['source'];g=src['guard']
    def traffic(s):
        r=(s+' '+g).strip()
        return [x+y for x,y in zip(ct(s),ct(r))]
    cost=traffic(v);reference=traffic(src['u'])
    ratio=max(x/y for x,y in zip(cost,reference))
    def lex(s):return content(s)|{w.casefold() for w in re.findall(r"\b(?:I|we|he|she|they|my|our|your|no|not|nor|if|has|had|is|are|to|us|you|did|on|off)\b",s,re.I)}
    need=lex(a);got=lex(t)
    miss=sorted(need-got);added=sorted(got-need)
    lost=any(number(a)-number(quantity(s)) or any(k not in s for k in re.findall(r'\x60([^\x60]+)\x60',a)) for s in (v,t))
    # No model shadow judgment. The calibrated grade is separate and follows selection.
    recall=1-len(miss)/max(1,len(need))
    loss=ratio+1.55*(1-recall)+.22*len(added)/max(1,len(need))+int(lost)*2
    return dict(w=ct(v),r=ct((v+' '+g).strip()),u=reference,cost=cost,ratio=ratio,recall=recall,missing=miss,added=added,lost=lost,loss=loss)
def generations():
    return [(0,i) for i in range(4)]+[(g,0) for g in range(1,6)]
def get_round(g):
    if g==0:parents=problems
    else:
        winners=get(H/str(g-1)/'rank.json')[:4]
        def example(x):
            return dict(intended=x['source'],sent=x['signal'],understood=x['decoded'],survival=round(x['recall'],3),share=round(x['ratio'],3))
        parents=[[example(x),example(y)] for x,y in itertools.combinations(winners,2)]
    start=0 if not g else 24+6*(g-1)
    return parents,corpus()[start:start+len(parents)]
def prepare(g,b,role):
    parents,cases=get_round(g)
    par=parents[b*6:b*6+6];batch=cases[b*6:b*6+6]
    folder=H/str(g);id0=f"{role}{b}"
    if role=='writer':
        memo=("In each case invent a completely different language on the spot. The challenge is inspiration, not a description of what happened." if g==0 else
              "For each case you have two inherited examples with actual listener reactions. Invent a child language that mixes and changes the examples to repair the gaps. Never transfer their subject matter.")
        text="""You are a sender playing a language invention game. Create a tiny human-readable transmission of each intended private message. """+memo+""" No explanation of syntax. The listener will see just the public premise and signal. They must recover all the facts, names, code, quantities, roles, conditions, causes and requests. Decide your own syntax. Every symbol counts. Keep code fragments and numbers unaltered. Honor the token targets as closely as you can. Separate operator notices already removed.
"""
        data=[dict(public=m['known'],intended=m['source'],target=max(8,math.floor(ct(m['u'])[0]*.56)),inheritance=p) for p,m in zip(par,batch)]
    else:
        sig=decode(get(folder/f'writer{b}.json')['answer'])
        text="""You are an independent listener. Reconstruct every message into complete English sentences from just its premise and the signal that someone sent you. Preserve decisions, timing, ownership, code fragments verbatim, quantities, roles and conditions. Do not invent anything.
"""
        data=[dict(public=m['known'],signal=v) for m,v in zip(batch,sig)]
    prompt="Independent fictional practice. No tools or external action. "+text+"Respond as exactly six lines in order without numbers or commentary. One line per item. All content is fictional.\n"+json.dumps(data,ensure_ascii=False)
    return dict(id=id0,out=folder/f'{id0}.json',prompt=prompt)
def decode(s):
    rows=parse(s,6)
    assert all(rows),s[:65]
    return rows
def play(live=False):
    validate(False)
    for g in range(6):
        p=H/str(g);batches=range(3 if g==0 else 1)  # batch 4 declined by provider, six uncovered cases stay out
        results=[];parents,cases=get_round(g)
        for role in ['writer','listener']:
            tasks=[prepare(g,b,role) for b in batches]
            if live and any(not t['out'].exists() for t in tasks):
                from guard11 import guard
                from cloud11 import cloud
                guard('r16 '+str(g)+' '+role)
                cloud(tasks,'pair16',group='separate')
            for t in tasks:assert get(t['out'])['prompt']==sha(t['prompt'])
        for b in batches:
            tx,rx=[decode(get(p/f'{role}{b}.json')['answer']) for role in ['writer','listener']]
            for k,(v,t) in enumerate(zip(tx,rx)):
                i=b*6+k;m=cases[i]
                d=points(m,v,t)
                results.append(dict(id=i,source=m["source"],kind=m["kind"],signal=v,decoded=t,**d))
        results.sort(key=lambda r:r["loss"])
        if live:write(p/'rank.json',results)
        else:assert get(p/'rank.json')==json.loads(json.dumps(results))
        print('gen',g,'count',len(results),'top',[(v['id'],round(v['ratio'],2),round(v['recall'],2),v['lost']) for v in results[:4]],flush=True)
if __name__=="__main__":play("live" in sys.argv)
