"""Controlled input: no message drafting, no knowledge of rival books."""
from r31_plan import *
from collections import Counter
import re,sys
def parse_author(i):
    v=get(D31/'authors'/f'{i}.json')
    assert v['prompt']==sha(author(i))==get(D31/'manifest.json')['sources'][i]
    if 'error' in v:raise RuntimeError(('unavailable source',i))
    lines=[s.strip() for s in v['answer'].splitlines() if s.strip()]
    assert len(lines)==LENGTHS[i],(i,len(lines))
    out=[]
    for k,(s,kind) in enumerate(zip(lines,schedule()[i]),1):
        m=re.fullmatch(fr'{k}[.):]?\s+(.+?)\s*\|\s*([^|]*)',s)
        if not m:raise ValueError([i,k,s])
        x,y=m[1].strip(),m[2].strip()
        if y in ('-','—','–'):y=''
        out.append(dict(case=i,turn=k,kind=kind,facts=x,notice=y))
    return out
def lock():
    m=[v for i in range(3) for v in parse_author(i)]
    assert len(m)==62 and len(set(v['kind'] for v in m))==12
    write(D31/'facts.json',m)
    print(Counter(v['kind'] for v in m),sum(bool(x['notice']) for x in m))
if __name__=='__main__':
    if 'live' in sys.argv:
        import run12
        run12.BASE=D31
        jobs=[dict(id=f'author{i}',role='author',out=D31/'authors'/f'{i}.json',prompt=author(i)) for i in range(3)]
        run12.group('r31','three independent facts-only assignments',jobs,71)
    lock()
