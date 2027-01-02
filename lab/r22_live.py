"""All four ten-turn conversations batched together for all methods. Same two desks per arm."""
from r22_authors import *
from r13_receipt import trained
from r17_pack import archived
G=r"""A thought starts with a digit group followed by open arguments. Each signal has three digits, including leading zeroes. Each digit is a slot. 1st controls actor and time. 2nd spells out the event. 3rd connects the next thought.
Actor 0 no assumed actor 1 I did 2 I will 3 we did 4 we will 5 you did 6 please do 7 can you 8 did you 9 I suggest
Event 0 literal predicate 1 checked subject against comparison 2 changed subject from old to new 3 found issue 4 completed step 5 observed event 6 corrected earlier statement 7 kept item unchanged 8 need your reply about 9 ask whether
Link 0 end 1 and 2 but 3 because 4 therefore 5 then 6 while 7 if 8 before 9 after
Put a slash between arguments of a check or a change. Other literal details stay inside that thought. Write connected thoughts in order, separated by a space. Keep facts without inventing owners or evidence. A leading ~ escapes a literal statement. Operator sentences after the signals stay in full. An exact name can be introduced once with X=name; then X can be used within that conversation. Never reuse across conversations. Keep numbers and units. A single period stays a period.
"""
def page():
    j=get(O/'practice.json')
    return dict(prior="Every ten lines starts a new, independent conversation. Within each one line 1, 3, 5, 7, 9 come from one participant, line 2, 4, 6, 8, 10 from the other. In order:\n"+'\n'.join(q['prior'] for q in j),messages=[m for q in j for m in q['messages']])
def test(a,book='',live=False,always=True):
    j=page();ms=j['messages'];p=O/a
    assert len(ms)==40
    if a in ('normal','ultra'):prompt=compose(j,a)
    else:prompt=header(j)+book+"""Write packed messages. Use as few tokens as possible and preserve every fact, contrast, question, role, next action and limit. The service already carries notices separately. The reader has your same book. One nonempty line per message in order, 40 lines, no headings, line numbers or explanations.
"""+'\n'.join(body(m) for m in ms)
    tx=ask(p/'sender.json',prompt,live)
    sent=tx['answer'][-1];s=parse(sent,40)
    if not all(s):raise ValueError("framing")
    wires=[(v+' '+literal(m)).rstrip() for v,m in zip(s,ms)]
    w=ct(sent);r=ct('\n'.join(wires));both=[x+y for x,y in zip(w,r)]
    print(a,"write",w,"read",r,"both",both,flush=True)
    v=dict(write=w,read=r,total=both,bill=dict(client(tx)),book=ct(book))
    if always or both[0]<=.7*get(O/'ultra/score.json')['total'][0]:
        rx=ask(p/'reader.json',trained(j,wires,book),live)
        rec=recover(wires,rx['answer'][-1]);score=fair(list(zip(ms,wires,rec)),p/'grades',live)
        z=archived(j,p,wires,rx,score,live)
        v.update(right=score['right'],bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(a,v.get('right'),v['bill']['cli'],flush=True)
def collect(a,b):
    if (O/a/'unavailable.json').exists():return
    try:test(a,b,True)
    except (PermissionError,ConnectionError,ValueError) as e:
        if re.search('quota|limit|credit',str(e),re.I):raise
        write(O/a/'unavailable.json',dict(reason=type(e).__name__));print(a,'unavailable',flush=True)
if __name__=="__main__":
    from guard11 import batch
    validate(False)
    write(O/'root.json',dict(guide=G,source=sha(json.dumps(page(),ensure_ascii=False))))
    batch(collect,[('normal',''),('ultra',''),('triple',G)],3)
