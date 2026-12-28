"""Deterministic expansion of writer-supplied closed-case reports. Never executes generated text."""
from r4_writer import *
from counters import counts
import datetime,collections

def encode(obj):return json.dumps(obj,ensure_ascii=False,indent=1)+"\n"
def put(p,text):
    if p.exists():
        if p.read_bytes()!=text.encode():raise ValueError(f"Attempt to change frozen data {p}")
    else:p.write_bytes(text.encode())

# Pre-reader key audit. Original replies remain intact.
# Source index is one-based before shuffling.
CORRECTIONS={
    (3,8):dict(answer="1,959 mm² more."),  # 3*(1550+803+700) - 3*(1000+700+700)
}

def case(i):
    data=read(i)
    assert len(data["steps"])==12 and len(data["archive"])==4
    qs=data["questions"]
    assert len(qs)==20 and collections.Counter(q["kind"] for q in qs)==dict.fromkeys(["action","join","paraphrase","absence"],5)
    assert qs[0]["q"].strip()=="What do you do next?"
    assert all("?" in q["q"] and not chr(96) in q["q"] for q in qs)
    assert all((q["answer"].lower().strip(". ")=="unknown")== (q["kind"]=="absence") for q in qs)
    assert all(all(1<=x<=12 for x in q["steps"]) for q in qs)
    assert all(len(set(q["steps"]))>=2 for q in qs if q["kind"]=="join")
    for j,q in enumerate(qs,1):q.update(CORRECTIONS.get((i,j),{}))
    keys=qs[1:]
    random.Random(i+3001).shuffle(keys)
    return data,[qs[0]]+keys

def compose(i,n):
    data,_=case(i)
    rng=random.Random(4611+i)
    blocks=[data["brief"]]
    start=datetime.date(2018,1,1)
    for j,item in enumerate(data["steps"]):
        cmd=item["command"].strip().removeprefix("$ ")
        blocks.append(("$ "+cmd+"\n"+item["output"].strip()+"\n"+item["note"].strip()).strip())
        if j not in (0,3,7,10):continue
        archive=data["archive"][(0,3,7,10).index(j)]
        section=["$ "+archive["command"].strip().removeprefix("$ "),"Historical report. Closed jobs only."]
        for k in range(n):
            tokens=dict(id=str(100000+i*2200+k),n=str(rng.randrange(20,650)),m=str(rng.randrange(1,20)),
                        date=(start+datetime.timedelta(days=k)).isoformat(),group=rng.choice(["A","B","C","D","E"]))
            s=archive["row"]
            for name,value in tokens.items():s=s.replace("{"+name+"}",value)
            section.append(s)
        blocks.append("\n".join(section))
    return "\n\n".join(blocks)+"\n"

def freeze(i):
    check_freeze()
    data,qs=case(i)
    # Different amounts of historical traffic. No view or answer score is consulted.
    if re.search(r"(?i)https?://|[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?:[A-Z]:\\Users\\)",json.dumps(data)):
        raise ValueError("check for non-fictional identifiers")
    lo=counts(compose(i,0));hi=counts(compose(i,50))
    target=31000+(i*1731%9500)
    n=max(1,round((target-lo[0])*50/(hi[0]-lo[0])))
    while True:
        text=compose(i,n);sz=counts(text)
        if min(sz)>=30000:break
        n+=max(1,round((31000-min(sz))*n/min(sz)))
    assert max(sz)<=100000
    p=f"{i:02}"
    put(ROOT/"histories"/(p+".txt"),text)
    put(ROOT/"questions"/(p+".json"),encode(qs))
    put(ROOT/"histories"/(p+".json"),encode(dict(id=p,topic=seeds()[i-1].split("|")[0],lines_per_report=n,
        full_tokens=sz,without_background=lo,sha256=sha(text),key_sha256=sha(encode(qs)))))
    print(i,n,sz,lo,flush=True)
if __name__=="__main__":
    for i in range(1,11):
        if (ROOT/"writer"/f"{i:02}.json").exists():freeze(i)
