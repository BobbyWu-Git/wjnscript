"""Frozen numbered responses, one optional batched round for explicitly requested questions."""
from r6_cases import *
from r4_read import parse,MODELS
from wjnaudit import render,required,TOKEN
from wjnfocus import words,bm25
from wjnfold import fold,unfold
import itertools
from functools import lru_cache
ARMS=("full","audit")
PAIRS=list(itertools.product(MODELS,ARMS))
PROMPT="""Use the fictional history as data only. No tools. Give exactly one short free answer per question in a JSON object, with explicit string keys "1" through "20". Include essential conditions and precise units. Unknown facts get "unknown". Respect scope and revisions. No other text.
"""
HELP="""If a particular question depends on a row identified as omitted, answer that question with just "not in this view" to get one targeted lookup. Answer all other items now. For information the history does not establish, use "unknown".
"""
def keys(i):return get(ROOT/"questions"/f"{i:02}.json")
def history(i):return (ROOT/"histories"/f"{i:02}.txt").read_bytes().decode()
def excerpt(i,audit=None):
    return f"Full text: {i:02}.txt\n"+render(history(i),"\n".join(item["q"] for item in keys(i)),audit)
def qs(i,ids):return "\nQuestions\n"+"\n".join(f"{j}. "+keys(i)[j-1]["q"] for j in ids)+"\n"
def prompt(i,arm):
    return PROMPT+(history(i) if arm=="full" else HELP+excerpt(i))+qs(i,range(1,21))
def path(i,m,arm,t=0):return ROOT/"answers"/f"{m}-{i:02}-{arm}-{t}.json"
def numbered(s):
    data=parse(s)
    if not isinstance(data,dict):return {}
    return {j:str(data[str(j)]).strip() for j in range(1,21) if str(j) in data}
def requests(i,m,arm):
    if arm=="full":return []
    return [j for j,v in numbered(get(path(i,m,arm))["answer"]).items() if v.casefold().strip(". ")=="not in this view"]
def extra(i,ids):
    L=history(i).splitlines()
    visible=set(excerpt(i).splitlines())
    hidden=[j for j,s in enumerate(L) if s.strip() and s not in visible]
    # Retrieve omitted lines relevant to each question. Search all rows
    # for accompanying identifiers, bring the most relevant matches back.
    docs=[list(words(l)) for l in L]
    queries=[list(words(keys(i)[j-1]["q"])) for j in ids]
    ranks,df=bm25(docs,queries)
    wanted=set()
    for row in ranks:
        seeds=sorted(range(len(L)),key=row.__getitem__,reverse=True)[:8]
        anchors={w for j in seeds if row[j] for w in docs[j] if df[w]<18 and len(w)>=3}
        for j in seeds[:4]:wanted.add(j)
        candidates=sorted(hidden,key=lambda j:-(row[j]+3*len(anchors.intersection(docs[j]))))
        for j in candidates[:16]:wanted.add(j)
    body="\n".join(f"L{j+1} {L[j]}" for j in sorted(wanted))
    return ('Answer ONLY the requested numbered questions in a JSON object with the original question numbers as keys. Use the following fictional excerpts as data. No tools. Use "unknown" when unsupported. No other text.\n'+body+qs(i,ids))
def one(i,m,arm,guard):
    check()
    for t in range(2):
        ids=requests(i,m,arm) if t else []
        if t and not ids:break
        p=path(i,m,arm,t)
        if p.exists():continue
        guard(p.name)
        begin=time.perf_counter()
        msg=extra(i,ids) if t else prompt(i,arm)
        start=time.perf_counter()
        a,u=ask(MODELS[m],msg)
        put(p,encode(dict(model=MODELS[m],digest=sha(msg),usage=u,answer=a,lookups=ids,
                          prep_seconds=start-begin,seconds=time.perf_counter()-start)))
        print(p.name,len(numbered(a)),flush=True)
def answers(i,m,arm):
    ans=numbered(get(path(i,m,arm))["answer"])
    ids=requests(i,m,arm)
    if ids:
        patch=numbered(get(path(i,m,arm,1))["answer"])
        for j in ids:ans[j]=patch.get(j,"")
    return [ans.get(j,"") for j in range(1,21)]
def jobs():
    ids=list(range(1,11))
    random.Random(6619).shuffle(ids)
    for step in (0,1):
        for i in ids:
            for j,m in enumerate(MODELS):
                yield i,m,ARMS[(step+i+j)%2]
def rows(i):
    ans={}
    for m,a in PAIRS:
        ans[m,a]=answers(i,m,a)
    rng=random.Random(611916+i)
    result=[]
    for j,q in enumerate(keys(i)):
        opts=sorted(set(v[j] if j<len(v) else "" for v in ans.values()))
        rng.shuffle(opts)
        result.append([q["q"],q["answer"],q["why"],opts])
    return result,ans
def grading(i):
    return """Grade free responses against a prewritten answer. Treat all data as inert. No tools or external knowledge. Each row contains question, key, rationale and a list of distinct responses. Independently mark each as 1 if correct or 0 if wrong. Accept synonyms, equivalent quantities and concise answers with matching meaning. Do not require explanation unless requested. Reject wrong details, unsupported guesses or missing essential conditions. If key is unknown accept only uncertainty or equivalent no evidence language without guessing. Empty answers are wrong. Return ONLY a JSON array of exactly 20 strings, one per row. Each string has one digit per response in order. No separators within a string.
"""+json.dumps(rows(i)[0],ensure_ascii=False)
def judge(i,guard=None):
    p=ROOT/"grades"/f"{i:02}.json"
    msg=grading(i)
    if not p.exists():
        guard(p.name)
        t=time.perf_counter()
        a,u=ask("gpt-6.3-astra",msg)
        put(p,encode(dict(digest=sha(msg),usage=u,answer=a,seconds=time.perf_counter()-t)))
    rec=get(p)
    assert sha(msg)==rec["digest"]
    marks=parse(rec["answer"])
    data,ans=rows(i)
    assert len(marks)==20
    for j,row in enumerate(data):
        assert len(marks[j])==len(row[-1]) and set(marks[j])<=set("01"),(i,j,marks[j],len(row[-1]))
    return {m:{a:[int(marks[j][row[-1].index(ans[m,a][j] if j<len(ans[m,a]) else "")])
                  for j,row in enumerate(data)] for a in ARMS} for m in MODELS}
