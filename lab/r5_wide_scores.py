"""Development reading test on the known fourth set only."""
from r5_wide import *
import r4_grade
ARMS=["full","focus"]+WIDE
def path(i,m):return (D if m=="focus" else WD)/f"sol-{i:02}-{m}.json"
def one(i,m,guard):
    p=path(i,m)
    if p.exists():return
    q=PROMPT+(wide("R4",i,m) if m in WIDE else view("R4",i,m))+questions(i)
    guard(p.name)
    t=time.perf_counter()
    a,u=ask("gpt-6.2-sol",q)
    put(p,encode(dict(answer=a,digest=sha(q),seconds=time.perf_counter()-t,usage=u)))
def rows(i):
    ans={}
    for m in ARMS:
        p=path(i,m) if m!="full" else Path(f"round4/answers/Sol-{i:02}-full-0.json")
        a=json.loads(read(p))
        assert sha(PROMPT+(wide("R4",i,m) if m in WIDE else view("R4",i,m))+questions(i))==a["digest"]
        vals=parse(a["answer"])
        vals=((vals or [])+[""]*20)[:20]
        ans[m]=vals
    rng=random.Random(19562+i)
    data=[]
    for j,q in enumerate(keys(i)):
        opts=sorted(set(v[j] for v in ans.values()))
        rng.shuffle(opts)
        data.append([q["q"],q["answer"],q["why"],opts])
    return data,ans
def judge(i,guard=None):
    p=WD/f"judge-{i:02}.json"
    data,ans=rows(i)
    msg=r4_grade.prompt_grade(i).split("\n",1)[0]+"\n"+json.dumps(data,ensure_ascii=False)
    if not p.exists():
        guard(p.name)
        a,u=ask("gpt-6.3-astra",msg)
        put(p,encode(dict(answer=a,usage=u,digest=sha(msg))))
    rec=json.loads(read(p))
    assert sha(msg)==rec["digest"]
    marks=parse(rec["answer"])
    assert len(marks)==20
    for j,row in enumerate(data):
        assert len(marks[j])==len(row[-1]) and set(marks[j])<=set("01"),(i,j,marks[j],len(row[-1]))
    return {m:sum(int(marks[j][data[j][-1].index(v)]) for j,v in enumerate(ans[m])) for m in ARMS}
if __name__=="__main__":
    print(sum((collections.Counter(judge(i)) for i in range(1,11)),collections.Counter()))
