"""Keep the original broken intake scores beside corrected author-line framing. Never rerun the desks."""
from r15_trial import *
def unframe(j):
    for i,m in enumerate(j["messages"],1):
        assert m['text'].startswith(str(i)+' ')
        m['text']=m['text'].split(' ',1)[1]
    return j
def fix(a,live=False):
    p=P15/a
    v=standard(a,False)
    j=unframe(job())
    r=get(p/"archive.json")["records"]
    wire=[m['wire'] for m in r];recv=[m['received'] for m in r]
    out=p/'unframed'
    result=fair(list(zip(j['messages'],wire,recv)),out/"grades",live)
    return archive(out,j,get(p/'sender.json')['answer'][-1],wire,recv,result,v["client"],live)
if __name__=="__main__":
    validate(False)
    for a in ("normal","ultra"):fix(a,'live' in sys.argv)
