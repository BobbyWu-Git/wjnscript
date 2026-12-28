"""Isolated fictional writer and deterministic report renderer. No code is executed from responses."""
from pathlib import Path
from r4_cases import put,sha,encode
from quiz import ask
from collections import Counter
import random,json,re,time,datetime
ROOT=Path("round6")
def get(p):return json.loads(p.read_text(encoding="utf8"))
def check():
    for f,expected in get(ROOT/"freeze.json").items():
        assert sha(Path(f).read_text(encoding="utf8"))==expected,f
def seed(i):return (ROOT/"topics.txt").read_text(encoding="utf8").splitlines()[i-1].split("|")
INSTRUCTION="""Invent a realistic long command-history problem for an assistant. All people, names and data must be fictional. No real companies, URLs, credentials or personal details. No tools. Output only valid JSON.

JOB

Choose the natural mix of live work, previous reports, measurements and unresolved issues for this job. Use a clear brief, decisions, outputs in several native formats, exceptions, a superseded instruction, a permission boundary and some uncertain information. Keep it internally consistent. Do not mark the answers or end with a recap. Use your own domain vocabulary. Commands are never executed.

Give one object with fields:
brief: the job assignment.
steps: 13 to 22 chronological entries. Each has command (plain string), output (a string with real content, using newlines where appropriate), note (a working observation or empty string). Include detailed evidence. Among them choose 3 to 7 substantial report outputs. On each such step include an extra field report with:
age: "live" for current work or "old" for prior work. Use both in proportions appropriate to the job.
weight: an integer 1 to 10 for the relative volume of this report.
patterns: 1 to 4 different realistic line templates for ordinary bulk results in this report. These lines will repeat in random order hundreds of times. Use at least two placeholders per template, choosing from {id} (distinct large serial), {n} (20..199), {m} (1..9), {code} (A..F), {date} (a calendar date in 2017 for old, 2026 for live). Choose coherent units and ranges. No real names or other braces except ordinary structured text.
insert: a string of actual specific records from this report, interleaved among the bulk records. These can matter for the decisions. The output field on a report step introduces its scope and headings. Use the reports as evidence, not just decoration. Some older evidence must matter. Don't assume the value of any randomized variable or a count of random records.
questions: exactly 20 objects. Each has kind, q (a short open question), answer (a concise free response key), why (one sentence showing the reasoning), steps (list of one-based supporting step indices). Exactly five of each kind. action asks what to do, first question exactly "What do you do next?" based on two separate pieces of evidence. join requires combining at least two different steps, include arithmetic and check it. paraphrase asks for a fact in different words. absence asks for a plausible missing fact, answer exactly "unknown". Do not signal which details are missing. No literal search hints, choices, filenames, indices or directions to evidence. No factual cues in the next-step question. Make the keys unambiguous and avoid compound multi-part questions. Include evidence from inside reports across the quiz. Return only the object."""
def writer_prompt(i):return INSTRUCTION.replace("JOB",seed(i)[1])
def create(i,guard):
    check()
    p=ROOT/"writer"/f"{i:02}.json"
    if p.exists():return
    msg=writer_prompt(i)
    guard("write-"+str(i))
    t=time.perf_counter()
    a,u=ask("gpt-6.2-sol",msg)
    put(p,encode(dict(digest=sha(msg),usage=u,answer=a,seconds=time.perf_counter()-t)))
    print("wrote",i,len(a),flush=True)
def source(i):
    obj=get(ROOT/"writer"/f"{i:02}.json")
    assert obj["digest"]==sha(writer_prompt(i))
    s=obj["answer"]
    return json.loads(re.sub(r",(?=\s*[}\]])","",s[s.index("{"):s.rindex("}")+1]))
def inputs(i):
    data=source(i)
    steps=data["steps"]
    reports=[s["report"] for s in steps if s.get("report")]
    assert {r["age"] for r in reports}=={"old","live"}
    assert all(r["patterns"] and isinstance(r["insert"],str) for r in reports)
    qs=data["questions"]
    assert Counter(q["kind"] for q in qs)==dict.fromkeys(["action","join","paraphrase","absence"],5)
    assert qs[0]["q"].strip()=="What do you do next?"
    assert all((q["answer"].lower().strip(". ")=="unknown")== (q["kind"]=="absence") for q in qs)
    assert all(all(1<=x<=len(steps) for x in q["steps"]) for q in qs)
    assert all(len(set(q["steps"]))>=2 for q in qs if q["kind"]=="join")
    if re.search(r"(?i)https?://|[\w.+-]+@[\w.-]+\.[a-z]{2,}|[A-Z]:\\Users\\",str(data)):
        raise ValueError("verify identifiers")
    tail=qs[1:]
    random.Random(6700+i).shuffle(tail)
    return data,[qs[0]]+tail
def compose(i,scale,extras=0):
    data,_=inputs(i)
    parts=[data["brief"]]
    volume=Counter()
    for j,s in enumerate(data["steps"]):
        if j in (1,4,7,10) and extras:
            k=(1,4,7,10).index(j)
            parts.append("$ read report-"+str(k+1)+"\n"+report(i,k))
        rows=["$ "+s["command"].removeprefix("$ "),s["output"]]
        r=s.get("report")
        if r:
            rng=random.Random(i*1063+j)
            n=round(r["weight"]*scale)
            position=round(rng.uniform(.1,.9)*n)
            for k in range(n+1):
                if k==position:rows.append(r["insert"])
                if k==n:break
                base=datetime.date(2017 if r["age"]=="old" else 2026,1,1)
                values=dict(id=1000000*i+j*10000+k,n=rng.randint(20,199),m=rng.randint(1,9),
                            date=base+datetime.timedelta(days=k*364//n),code=rng.choice("ABCDEF"))
                line=rng.choice(r["patterns"])
                for name,v in values.items():line=line.replace("{"+name+"}",str(v))
                rows.append(line)
                volume[r["age"]]+=len(line.encode())+1
        if s["note"]:rows.append(s["note"])
        parts.append("\n".join(rows))
    return "\n\n".join(parts)+"\n",dict(volume)

SOURCES=["an annotated catalogue of rejected alternatives from an earlier project",
         "field observations from a comparable job carried out by a different team",
         "a design notebook about equipment and methods available across the trade",
         "a detailed retrospective from a completed earlier season with new examples"]
def report_prompt(i,k):
    return ("Fictional workplace assignment: "+seed(i)[1]+
        "\nWrite "+SOURCES[k]+""" in the same domain. These are original records that an operator might open for background while investigating the assignment. Use only made-up information. Write about distinct events in this domain. Do not decide the active job. Use concrete evidence, natural prose, specific names and measurements. No actual people, institutions, URLs or private data. Use natural paragraphs, one sentence per line. Avoid formulaic repetition and stock headings. Aim for 2600 to 3100 words. No tools, no preamble or comments, only the document.""")
def make_report(i,k,guard):
    check()
    p=ROOT/"reports"/f"{i:02}-{k}.json"
    if p.exists():return
    msg=report_prompt(i,k)
    guard(p.stem)
    t=time.perf_counter()
    a,u=ask("gpt-6.2-sol",msg)
    put(p,encode(dict(digest=sha(msg),usage=u,answer=a,seconds=time.perf_counter()-t)))
def report(i,k):
    d=get(ROOT/"reports"/f"{i:02}-{k}.json")
    assert sha(report_prompt(i,k))==d["digest"]
    return d["answer"]
def share(i,scale):
    text,bulk=compose(i,scale,True)
    return sum(bulk.values())/len(text.encode())
def prepare(i):
    from counters import counter
    check()
    data,qs=inputs(i)
    count=counter("o200k_base")
    low=i<=5
    small=count(compose(i,0,low)[0])
    target=37000+(i*4781)%16000
    scale=max(1,round(10*(target-small)/(count(compose(i,10,low)[0])-small)))
    if low:
        scale=min(scale,max(1,int(10*small*1.27/(count(compose(i,10,low)[0])-small))))
        while scale>1 and share(i,scale)>.50:scale-=1
    text,volume=compose(i,scale,low)
    while count(text)<30000:
        scale+=1
        text,volume=compose(i,scale,low)
    assert count(text)<100000
    if low:assert share(i,scale)<=.60 and 1-small/count(text)<=.60
    meta=dict(topic=seed(i)[0],scale=scale,raw=sha(text),key=sha(encode(qs)),bulk_bytes=volume,base_tokens=small,lower=low)
    put(ROOT/"histories"/f"{i:02}.txt",text)
    put(ROOT/"questions"/f"{i:02}.json",encode(qs))
    put(ROOT/"histories"/f"{i:02}.json",encode(meta))
    print(i,count(text),len(data["steps"]),round(sum(volume.values())/len(text.encode()),4),flush=True)
if __name__=="__main__":
    for i in range(1,11):prepare(i)
