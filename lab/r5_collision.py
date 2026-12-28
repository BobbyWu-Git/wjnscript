"""Reproduce an ambiguity in the frozen view without changing any fixture."""
from r5b_read import history,excerpt,source,check
from wjnledger import render
from decimal import Decimal
from collections import Counter

def verify():
    check()
    raw=history(1)
    original="N31,max_bottom_mm=7.3,contact_band=clear"
    assert raw.count(original)==1
    alternatives=[]
    for value in ("7.3","7.9"):
        changed=raw.replace(original,original.replace("7.3",value))
        alternatives.append((render(changed),Decimal(value)-Decimal("7.0")))
    assert alternatives[0][0]==alternatives[1][0]
    assert alternatives[0][1]!=alternatives[1][1]
    print("Rill Blue. Equal views. Correct excesses",*(a[1] for a in alternatives))
    total=lost=0
    for i in range(1,11):
        visible=Counter(excerpt(i).splitlines())
        inserted=Counter(l for x in source(i)["steps"] if x.get("report")
                         for l in x["report"]["insert"].splitlines() if l.strip())
        n=sum((inserted-visible).values())
        total+=sum(inserted.values())
        lost+=n
        if n:print("job",i,"missing inserted lines",n)
    print("Missing",lost,"of",total)
if __name__=="__main__":verify()
