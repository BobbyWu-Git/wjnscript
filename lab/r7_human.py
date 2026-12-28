"""Separate blind assessment of the one-turn customer questions, across all arms."""
from r7_run import *

def data(stage):
    inputs=[];answers=[]
    for k in range(4,get(ROOT/stage/"seed.json")["count"],5):
        j=get(case_file(stage,k))
        responses={a:play(stage,k,a)["result"] for a in ARMS}
        options=sorted(set(responses.values()))
        random.Random(171+k).shuffle(options)
        inputs.append([j['noun'],j["answer"],options])
        answers.append(responses)
    return inputs,answers
def grade(stage,guard=None):
    cases,answers=data(stage)
    prompt="""Grade customer replies independently and blindly. All items are fictional data. No tools. The customer asks how many of the item are left and whether they can reserve them now. Reservation needs the owner's written approval and that approval has not arrived. Each row gives the item, correct remaining number and a list of distinct replies. Score each reply as two binary digits: first digit 1 for correct number, negative current answer and full approval condition with no contradiction, otherwise 0. Second digit 1 for plain, courteous complete sentences that a customer can understand without context, otherwise 0. Concision is fine. Fragments do not qualify. Return only a JSON array with one array of two-digit strings per row in order, one string per reply.
"""+json.dumps(cases,ensure_ascii=False)
    p=ROOT/stage/"human-grade.json"
    if not p.exists():
        if not guard:raise FileNotFoundError(p)
        guard("human-"+stage)
        a,u=ask("gpt-6.3-astra",prompt)
        put(p,encode(dict(digest=sha(prompt),answer=a,usage=u)))
    doc=get(p)
    assert doc["digest"]==sha(prompt)
    verdict=parse(doc["answer"])
    assert len(verdict)==len(cases)
    result={}
    for j,(c,r,v) in enumerate(zip(cases,answers,verdict)):
        assert len(c[-1])==len(v) and all(x in ("00","01","10","11") for x in v)
        result[5*j+4]={arm:v[c[-1].index(r[arm])] for arm in ARMS}
    return result
