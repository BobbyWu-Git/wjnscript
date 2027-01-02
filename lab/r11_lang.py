"""Common measured boundary. Prior, author, delivery and literal notices are distinct."""
from r11_data import *
from collections import Counter
from functools import lru_cache
from counters import counts,NAMES
from r8_run import intro
ct=lru_cache(None)(counts)
def split(t):
    # Author markup is supplemented by a conservative, frozen cue list.
    explicit=re.findall(r'\{\{(.*?)\}\}',t)
    rest=re.sub(r'\{\{.*?\}\}'," ",t)
    guards=[];plain=[]
    for sentence in re.split(r'(?<=[.!?])\s+',rest.strip()):
        if not sentence:continue
        if re.search(r"\b(warn(?:ing)?|unsafe|forbidden|prohibit\w*|ban(?:ned)?|never|not allowed|must not|do not|don['’]t|cannot|can['’]t|avoid|unsure|unknown|uncertain\w*|unclear|unverified|unconfirmed|unresolved|doubt\w*|may|might|perhaps|could|probably|possibly|likely|permission|allow(?:ed)?|permitted|authori[sz]\w*|irreversible|approved|unapproved|unavailable|no evidence)\b",sentence,re.I):
            guards.append(sentence)
        else:plain.append(sentence)
    return " ".join(plain)," ".join(explicit+guards)
def raw(m):return m['text'].replace("{{","").replace("}}","")
def body(m):return split(m["text"])[0] or "."
def literal(m):return split(m["text"])[1]
def packets(stage):
    return [dict(conv=i,page=k//10,prior=doc["prior"],messages=doc["messages"][k:k+10],trade=doc["trade"]) for i,doc in enumerate(setof(stage)) for k in range(0,len(doc['messages']),10)]
def number(t):
    return Counter(re.findall(r'(?<!\d)\d+(?:[.:/]\d+)*',t))
def content(t):
    common=set("that the are how then from and with for but still those this which through out when into there they them was has had what before after because you our their its where have were would will can about under over now some".split())
    return set(x[:5] for x in re.findall("[a-z]{3,}",t.lower()) if x not in common)
def sample(turn=0):
    grouped={k:[] for k in TYPES}
    for j in setof("practice"):
        for m in j["messages"]:
            if body(m)!=".":grouped[m["kind"]].append((body(m),j["prior"]))
    return [grouped[k][turn%len(grouped[k])] for k in TYPES]
def parse_lines(a,n):
    lines=[s.strip() for s in a.strip().splitlines() if s.strip()]
    if len(lines)!=n:return ['']*n
    return [re.sub(rf'^{i}[.):]\s*','',x) for i,x in enumerate(lines,1)]
def pair_score(encoded,decoded,turn):
    cost=[0]*4;miss=coverage=errors=0
    for (source,prior),code,read in zip(sample(turn),encoded,decoded):
        missing=number(source)-number(code)
        miss+=sum(missing.values())
        terms=content(source)
        coverage+=len(terms & content(read))/max(1,len(terms))
        errors+=int(not read or bool(number(source)-number(read)))
        for j,n in enumerate(ct(code)):cost[j]+=2*n
    recall=coverage/len(TYPES)
    return dict(loss=round(max(cost)/12+100*(1-recall)+12*errors+15*miss,3),both=cost,recall=recall,errors=errors,lost_numbers=miss)
