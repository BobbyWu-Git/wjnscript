"""Separate, model-directed evidence test. Re-read the entire working view on the second call."""
from context_read import *
from wjnfold import search,unfold,fold,fetch
from counters import counts

POLICY="""You are selecting evidence for a separate answering turn. No external tools. Read this local view and questions. If information is missing, return ONE JSON array of up to 18 literal strings to find in the original history. Backtick anchors in the questions may help. A precise substring is best. Each literal yields up to 6 matches. To read specific lines, a string such as "@2:1-5" requests those lines of one block. Do not answer yet, add no explanation or markdown. If nothing missing return [].\n"""

def select(m,i):
    msg=POLICY+body(i,"view")+quiz(i)
    p=D/"answers"/f"{m}-{i:02}-select.json"
    if not p.exists():
        if m=="Haiku":
            from context_haiku import call
            reply,usage=call(msg)
        else:reply,usage=ask(MODELS[m],msg)
        with p.open("x",encoding="utf8") as f:json.dump(dict(digest=digest(msg),answer=reply,usage=usage),f,indent=2)
    data=json.loads(p.read_text())
    assert data["digest"]==digest(msg)
    try:
        terms=json.loads(data["answer"])
        if not isinstance(terms,list) or not all(isinstance(t,str) for t in terms):terms=[]
    except ValueError:terms=[]
    terms=list(dict.fromkeys(terms[:18]))
    store=fold(raw(i).encode())
    doc=unfold(store)
    requests=[s for s in terms if re.fullmatch(r"@\d+:\d+-\d+",s)]
    result=search(doc,[s for s in terms if s not in requests])
    for address in requests:
        try:result+="\n"+address+"\n"+fetch(doc,address)[:3600]
        except ValueError:result+="\n"+address+" invalid range"
    view=body(i,"view")+"\nRequested evidence\n"+result+"\n"
    (D/"arms"/f"{i:02}-directed{m}.txt").write_bytes(view.encode())
    return msg,data["answer"]

def run(m,permit=lambda:True):
    for i in range(1,11):
        if filename(m,i,"directed"+m).exists():continue
        if not permit():return
        select(m,i)
        if not permit():return
        respond(m,i,"directed"+m)
def report(m):
    data=[]
    for i in range(1,11):
        mode="directed"+m
        if not filename(m,i,mode).exists():continue
        msg=POLICY+body(i,"view")+quiz(i)
        saved=json.loads((D/"answers"/f"{m}-{i:02}-select.json").read_text())
        assert saved['digest']==digest(msg)
        reply=saved["answer"]
        data.append(dict(case=i,selector=counts(msg),request=counts(reply),reader=counts(task(i,mode)),result=score(m,i,mode)))
    return data
if __name__=="__main__":
    if sys.argv[1:]:
        for m in sys.argv[1:]:run(m)
    else:
        data={m:report(m) for m in MODELS}
        (D/"directed.json").write_text(json.dumps(data,indent=1)+"\n")
        for m,rows in data.items():
            print(m,len(rows),sum(r["result"]["hits"] for r in rows),sum(sum(r[k][0] for k in ("selector","request","reader")) for r in rows))
