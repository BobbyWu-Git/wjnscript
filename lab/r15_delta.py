"""The sender's pre-observation forecast is local. Receiver sees only plan and differences."""
from r15_framing import *
from r15_prediction import analyze
def delta(live=False):
    validate(False)
    j=job();m=j["messages"];p=P15/'delta'
    forecast=get(P15/'design/forecast.json')['answer']
    script="""One day every five lines in order. The plan is already known. Each line reports only the difference from reasonable expectations. Recover the intended message from what changes or is confirmed in that day's plan. A planned action is not evidence that it occurred. """
    prompt=header(j)+script+"""As the sender you previously wrote your private forecast of the other desk's assumptions. Now communicate only what they would get wrong. Use short natural fragments. Never affirm an incorrect expectation. The reader has the plan but cannot see your private forecast. Keep every concrete observation, role, decision, condition, question, comparison, quantity and code. The service sends operator notices separately. Aim at 11 tokens per entry. The line numbers are framing only. No numbering in your answer. Send exactly 50 nonempty individual lines in order.
Your earlier forecast:
"""+forecast+"\nWhat actually happened:\n"+"\n".join(body(t) for t in m)
    tx=ask(p/"sender.json",prompt,live)
    t=tx['answer'][-1];s=parse(t,50)
    if not all(s):raise ValueError("sender framing")
    wire=[(x+' '+literal(q)).rstrip() for x,q in zip(s,m)]
    u=get(P15/'ultra/score.json')['total']
    w=ct(t);r=ct('\n'.join(wire));fee=ct(forecast)
    both=[x+y for x,y in zip(w,r)]
    full=[x+y for x,y in zip(both,fee)]
    val=dict(write=w,read=r,forecast=fee,total=both,plus_forecast=full,ratio=[x/y for x,y in zip(full,u)],client_sender=client(tx),book=ct(script))
    if all(a<=.7*b for a,b in zip(full,u)):
        rx=ask(p/'reader.json',trained(j,wire,script),live)
        rcv=recover(wire,rx['answer'][-1])
        f=unframe(job())
        grade=fair(list(zip(f['messages'],wire,rcv)),p/'grades',live)
        val['recovery']=archive(p,f,t,wire,rcv,grade,bill(tx,rx),live)
    if live:write(p/'gate.json',val)
    else:assert get(p/'gate.json')==json.loads(json.dumps(val))
    print(val)
if __name__=="__main__":delta('live' in sys.argv)
