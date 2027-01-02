"""Practice on real prior knowledge. Establish and commit a public plan before any observations exist."""
from r13_practice import *
from guard11 import guard
from cloud11 import cloud
P15=root("r15")
base="Invented practice only. No tools, files or external actions. Write plain English. No proper people or company names, money, private information or real events. "
theme="Two desks are putting together a paper model of a town for a model railway exhibition."
def create():
    order0=order("practice")[7]
    schedule="\n".join(f'{i} {x}' for i,x in enumerate(order0,1))
    # One blind bootstrap, 10 densely connected subplots, no per-message slots.
    public=base+theme+""" Write their existing joint work plan from before assembly. Give each of ten phases on successive days five concrete interrelated details that those desks would already know. Make it a realistic plan with dimensions and named model pieces, occasional little plotter configuration lines, who does what and when. Keep each phase to 50 words. No invented future observations. Exactly ten lines numbered 1 through 10. No heading."""
    def send(k,q):
        p=P15/'design'/(k+'.json')
        if not p.exists():
            guard('practice15 '+k)
            cloud([dict(id=k,out=p,prompt=q)],'shared15',group='distinct')
        doc=get(p);assert doc['prompt']==sha(q)
        return doc['answer']
    plan=send("agreement",public)
    assert len(parse(plan,10))==10 and all(parse(plan,10))
    common=base+theme+"\nThe desks both have this plan:\n"+plan+"\n"
    forecast=send("forecast",common+"""You are the sending desk, before the actual messages exist. Write down what your counterpart already expects you to say in each of the next fifty turns on the basis of your agreement. Each five consecutive turns concern one day in order. Make a specific forecast, one to three natural sentences each, roughly 20 words. No heading. 50 lines numbered 1 through 50 in the requested order. Types:\n"""+schedule)
    assert all(parse(forecast,50))
    # The author never sees the sender forecasts. Avoid manufacturing matches or edits.
    actual=send("observations",common+"""Invent a fifty-message exchange during the work. One day per five consecutive messages in order. Write original, natural full messages between the desks as they learn and adapt. Include observations, setbacks, corrections, new information and new actions as appropriate. Do not use a template. Each has several meaningful facts, one number or numeric identifier, and roughly 30 to 50 words. Mark any warning, prohibition, permission, uncertainty or doubt as a full separate sentence wrapped in {{double braces}} for an operator. For a code change put the actual small plotter configuration in backticks. Number the lines 1 through 50. No heading. Types in order:\n"""+schedule)
    obs=parse(actual,50);assert all(obs)
    data=dict(prior=theme+"\n"+plan,messages=[dict(num=i,kind=k,text=t) for i,(k,t) in enumerate(zip(order0,obs),1)])
    write(P15/'public.json',dict(prior=plan,guess=parse(forecast,50)))
    write(P15/'private.json',data)
    print("public",ct(plan),"forecast",ct(forecast),"body",ct(actual))
if __name__=="__main__":create()
