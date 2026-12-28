"""Test evidence preservation on old cases before sealing the exception ledger."""
from r5_dev import *
from wjnledger import render
from test_focus import CAUTIONS
from counters import counter

def retention():
    text="\n".join(("\n".join(["scan 500"]*50+[s]) for s in CAUTIONS))
    assert len(CAUTIONS)==40 and all(s in render(text).splitlines() for s in CAUTIONS)
    print("40 / 40")
    count=counter("o200k_base")
    for g in ["R3","R3b","R4"]:
        total=hits=tok=0
        for i in range(1,11):
            raw,qs=job(g,i)
            s=render(raw)
            tok+=count(s)
            vocab=set(words(s))
            src=set(words(raw))
            for q in qs:
                gold=(set(words(q["answer"]))-set(words(q["q"])))&src
                hits+=len(gold&vocab)
                total+=len(gold)
        print(g,tok,hits,total)
if __name__=="__main__":retention()
