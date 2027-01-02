"""Version 2 of the practice ruler. Re-score the SAME saved answers."""
from r12_controls import *
WORDS="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
def quantity(t):
    # Equivalence is confined to isolated cardinal words and explicit duration expressions.
    t=re.sub(r"(?<![\w.-])("+"|".join(WORDS)+r")(?![\w-])",lambda m:str(WORDS.index(m[1].lower())),t,flags=re.I)
    t=re.sub(r"\b(\d+)\s+minutes?\s+and\s+(\d+)\s+seconds?\b",lambda m:f"{m[1]}:{int(m[2]):02d}",t,flags=re.I)
    return t
def equivalent_form(t):
    return norm(quantity(t))
def recover(wire,reply):
    parsed=parse(reply,len(wire))
    if not all(parsed) and norm(" ".join(wire))==norm(reply):return list(wire)
    return parsed
def rule(m,wire,received):
    if not wire or not received:return "missing"
    if literal(m) and literal(m) not in wire:return "notice"
    for t in [wire,received]:
        if number(raw(m))-number(quantity(t)):return "quantity"
        if any(x not in t for x in re.findall(r'`([^`]+)`',raw(m))):return "code"
    order=" ".join(v for v in [body(m),literal(m)] if v)
    if equivalent_form(received) in (equivalent_form(raw(m)),equivalent_form(order)):return "literal"
    return None
def fair(rows,folder,live=False,prior=None):
    result={};pending=[]
    for idx,(m,wire,read) in enumerate(rows):
        k=str(idx);r=rule(m,wire,read)
        if r:result[k]=dict(right=(r=='literal'),why=r)
        elif prior and prior["judgments"][k]["why"]=="semantic":
            result[k]=prior["judgments"][k]
        else:pending.append((k,raw(m),read))
    random.Random(4917).shuffle(pending)
    score,ids,retries=judge(pending,folder,live)
    for idx,ok in score.items():result[idx]=dict(right=ok,why='semantic')
    report=dict(right=sum(r['right'] for r in result.values()),n=len(rows),judgments=result,ids=ids,retried=retries)
    if live:write(folder/'result.json',report)
    else:assert get(folder/'result.json')==json.loads(json.dumps(report))
    return report
def inputs(a):
    data=[]
    for i,j in enumerate(packets('practice')):
        tx,rx,r=exercise("practice",i,a,LAB)
        received=recover(r['wire'],rx['answer'][-1])
        data.extend(zip(j["messages"],r["wire"],received))
    return data
def baseline(a,live):
    prior=get(LAB/'grades'/a/'result.json') if a=="normal" else None
    rec=fair(inputs(a),LAB/"v2"/a,live,prior)
    print(a,rec["right"],rec["n"],rec["retried"])
    return rec
def validate(live):
    r=baseline('normal',live)
    cases=run_controls(False)
    for src,pos,a,b,c,d in CONTROLS:
        m=dict(text=src)
        w=body(m)+" "+literal(m)
        assert rule(m,w,pos) in ("literal",None)
        assert rule(m,w,pos.replace(a,b))!="literal" and rule(m,w,pos.replace(c,d))!="literal"
    print(cases)
    assert cases["positive"]==12 and cases["negative"]==24 and r["right"]>=92
    files=['r12_grade.py','r12_controls.py','r12_calibration.py','r12_ruler.py','r11_lang.py','r11_data.py']
    versions={p:sha(Path(p).read_bytes()) for p in files}
    if live:write(LAB/'ruler-freeze.json',versions)
    else:assert get(LAB/'ruler-freeze.json')==versions
if __name__=="__main__":validate('live' in sys.argv)
