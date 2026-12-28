"""Choose 500 distinct vocabulary targets from the invented benchmark only."""
import re,json,sys
from collections import Counter
from pathlib import Path
from lexical import CORE,lines
def pool():
    core=[r.split()[0] for r in CORE]
    words=Counter()
    phrases=Counter()
    for line in lines():
        seq=[w.lower() for w in re.findall(r"(?<![a-zA-Z0-9])[A-Za-z]+(?![a-zA-Z0-9])",line)]
        words.update(seq)
        phrases.update(t.lower() for t in re.findall(r"(?=\b([a-zA-Z]+ [a-zA-Z]+)\b)",line))
    ranked=sorted(words,key=lambda w:(-words[w],w))
    entries=list(dict.fromkeys(core+ranked))[:434]
    common=sorted((p for p in phrases if phrases[p]>1),key=lambda w:(-phrases[w],w))
    assert set(ranked[:300])<=set(entries)
    return entries+common[:66]
if __name__=="__main__":
    p=pool()
    assert len(p)==len(set(p))==500
    print(json.dumps(p))
