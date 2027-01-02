"""Practice only. One 50-turn thread, ten messages at a time."""
from r12_ruler import *
from r11_race import send_prompt
from replay_round5 import credits
P=ROOT/"practice50"
def conversation():
    lines=get(P/"author.json")["answer"].splitlines()
    assert len(lines)==51
    ms=[]
    for i,(k,l) in enumerate(zip(order("practice")[7],lines[1:]),1):
        assert re.match(rf"^{i}[.)]?\s",l)
        ms.append(dict(kind=k,text=l.split(" ",1)[1],num=i))
    return dict(prior=lines[0][6:],messages=ms,trade="wardrobe")
def forecast_prompt(j):
    return header(j)+"""You are the sender. Write down what the receiving desk would predict next, before you see any private evidence. The public sequence of speech acts below is your only other knowledge. Produce 50 specific plausible predictions of one short sentence each, not generic descriptions. One unnumbered single line for each of the 50 turns. No extra text.
"""+"\n".join(m["kind"] for m in j["messages"])
def controls(a,live=False):
    j=conversation()
    if a=="guess":return ask(P/'forecast.json',forecast_prompt(j),live)
    if a=="normal":return pair(a,compose(j,a),live)
    if a=="ultra":return pair(a,compose(j,a),live)
def pair(a,prompt,live=False,book="",delivering=None):
    j=conversation()
    path=P/a
    send=ask(path/"sender.json",prompt,live)
    lines=parse(send["answer"][-1],50)
    if not all(lines):raise ValueError("invalid sender framing "+a+" "+str(len(send['answer'][-1].splitlines())))
    wire=[(x+' '+literal(m)).rstrip() for x,m in zip(lines,j["messages"])]
    if delivering:wire=delivering(wire)
    read=ask(path/"reader.json",consume(j,wire,book),live)
    result=dict(wire=wire,actual=recover(wire,read['answer'][-1]))
    if live:write(path/'log.json',result)
    else:assert result==get(path/'log.json')
    return send,read,result
def basic(a):
    s,r,z=controls(a)
    src=conversation()["messages"]
    fee=ct(s["answer"][-1]);inbound=ct("\n".join(z["wire"]))
    return dict(written=fee,read=inbound,total=list(map(sum,zip(fee,inbound))),cli=sum(d["usage"]["input_tokens"]+d["usage"]["output_tokens"] for d in [s,r]),credits=sum(credits("Astra",d["usage"]) for d in (s,r)))
def grade(a,live):
    log=get(P/a/'log.json')
    return fair(list(zip(conversation()["messages"],log["wire"],log["actual"])),P/a/'grades',live)
if __name__=="__main__":
    from guard11 import batch
    validate(False)
    def run(a):
        controls(a,True)
        print(a,len(get(P/'forecast.json')["answer"][-1].splitlines()) if a=="guess" else basic(a),flush=True)
    batch(run,[("normal",),("ultra",),("guess",)],3)
