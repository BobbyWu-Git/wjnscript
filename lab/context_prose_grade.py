"""Blind post-hoc read. Grade separately so the frozen grades cannot change."""
from context_prose import *
def material(i):
    records=[json.loads(path(m,i,"prose").read_text()) for m in ("Sol","Astra")]
    msg=INSTR+retain(history(i).encode())+details(i)
    assert all(r["digest"]==digest(msg) for r in records)
    replies=[parse_array(r["answer"]) for r in records]
    assert all(len(x)==20 for x in replies)
    rng=random.Random(i+588)
    rows=[];ind=[]
    for j,q in enumerate(questions(i)):
        idx=rng.randint(0,1);ind.append(idx)
        rows.append([q["q"],q["answer"],q["why"],replies[idx][j],replies[1-idx][j]])
    asktext="""Grade free-response equivalence without tools. Each row has a question, correct answer, rationale, then two answers in random order. Accept synonyms, appropriate quantities, and equivalent brief answers. Do not require explanations. Reject wrong facts and missing essential conditions. For unknown accept only responses clearly reporting no evidence without guessing. Return exactly 20 binary strings in a JSON array, two digits per string in the order given, 1 right and 0 wrong, no explanation.\n"""+json.dumps(rows,ensure_ascii=False)
    return asktext,ind
def evaluate(i,live=False):
    msg,swap=material(i)
    p=B/"grades"/f"extra-{i:02}.json"
    if live and not p.exists():
        reply,u=ask(MODELS["Astra"],msg)
        p.write_text(json.dumps(dict(digest=digest(msg),answer=reply,usage=u)))
    rec=json.loads(p.read_text())
    assert rec["digest"]==digest(msg)
    values=parse_array(rec["answer"])
    assert len(values)==20 and all(v in ("00","01","10","11") for v in values)
    return [[int(v[idx^j]) for idx,v in zip(swap,values)] for j in range(2)]
if __name__=="__main__":
    for i in range(1,11):
        if (B/"grades"/f"extra-{i:02}.json").exists():print(i,[sum(z) for z in evaluate(i)])
