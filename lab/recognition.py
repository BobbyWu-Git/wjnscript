"""No-legend recognition test for the 500 selected signs."""
from acting import B,MODELS,haiku,ask,ThreadPoolExecutor
import json,hashlib,random,sys,re
def forms():
    rng=random.Random(31977)
    signs=json.loads((B/"selected.json").read_text(encoding="utf8"))
    classes={w:v.split("|")[-1] for w,v in json.loads((B/"candidates.json").read_text(encoding="utf8")).items()}
    rows=[]
    for w,x in signs.items():
        available=[y for y in signs if y!=w and classes[w]==classes[y]]
        if len(available)<2:available=[y for y in signs if y!=w]
        options=rng.sample(available,2)+[w]
        rng.shuffle(options)
        rows.append((w,json.dumps(x["sign"],ensure_ascii=False)+" "+ " ".join(a+"="+z for a,z in zip("ABC",options)), "ABC"[options.index(w)]))
    rng.shuffle(rows)
    for i in range(0,500,50):
        group=rows[i:i+50]
        msg="No tools. Interpret each independent sign as used in a work handover. No shared codebook. Pick the nearest meaning A, B or C, or D if unclear. Return exactly five lines of ten letters ABCD, in order. No other text.\n"
        for j,(_,q,_) in enumerate(group):msg+=str(j+1)+". "+q+"\n"
        yield msg,group

def call(model):
    for n,(text,group) in enumerate(forms()):
        p=B/"answers"/f"{model}-words-{n}.json"
        if p.exists():continue
        a,u=haiku(text) if model=="Haiku" else ask(MODELS[model],text)
        with p.open("x",encoding="utf8") as f:json.dump(dict(model=MODELS[model],digest=hashlib.sha256(text.encode()).hexdigest(),answer=a,usage=u),f,indent=2)
        print(model,n,len(a),flush=True)

def results():
    out={}
    for n,(text,group) in enumerate(forms()):
        for m in MODELS:
            p=B/"answers"/f"{m}-words-{n}.json"
            data=json.loads(p.read_text())
            assert data["digest"]==hashlib.sha256(text.encode()).hexdigest()
            answers=re.sub(r"\s+","",data["answer"].upper())
            if len(answers)!=50:print("format",m,n,len(answers))
            for i,(w,q,k) in enumerate(group):
                out.setdefault(w,{})[m]=answers[i:i+1]==k
    return out
if __name__=="__main__":
    if sys.argv[1:]:
        with ThreadPoolExecutor(3) as pool:list(pool.map(call,sys.argv[1:]))
    else:
        ok=results()
        print("correct",[(m,sum(x[m] for x in ok.values())) for m in MODELS],"all",sum(all(x.values()) for x in ok.values()))
