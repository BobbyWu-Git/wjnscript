"""Enumerate every 20-by-20 exception-free single-token Cartesian table.
A digit belongs only to the separate numeric slot. No spaces, no multicodepoint factor values.
"""
from r24_factor import *
from collections import defaultdict
import math,string
V25=root('r25')
def peel(edges,n):
    stats=[]
    while True:
        a,b=[Counter(s[h] for s in edges) for h in (0,1)]
        stats.append([len(edges),len(a),len(b)])
        viable={s for s in edges if a[s[0]]>=n and b[s[1]]>=n}
        if len(viable)==len(edges):return viable,stats
        edges=viable
def space():
    forms=vocab()
    allowed={s for s in forms if len(s)==2 and s.strip()==s and s.isprintable() and not any(c.isnumeric() for c in s)}
    edges,proof=peel(allowed,20)
    first=sorted(set(s[0] for s in edges));last=sorted(set(s[1] for s in edges))
    need=20;words=Counter()
    mask={y:sum(1<<i for i,x in enumerate(first) if x+y in edges) for y in last}
    outputs=[]
    # Branch by column, intersect legal rows. No column subset is visited twice.
    def walk(start,prefix,eligible):
        words[len(prefix)]+=1
        remain=need-len(prefix)
        if remain==0:
            opts=''.join(x for i,x in enumerate(first) if eligible>>i&1)
            outputs.append((prefix,opts,math.comb(len(opts),need)))
            return
        valid=[i for i in range(start,len(last)) if (eligible&mask[last[i]]).bit_count()>=need]
        if len(valid)<remain:return
        for i in valid[:len(valid)-remain+1]:
            walk(i+1,prefix+last[i],eligible&mask[last[i]])
    walk(0,'',(1<<len(first))-1)
    summary=dict(total=sum(n for x,y,n in outputs),subsets=len(outputs),proof=proof,nodes=words,
                 first=''.join(first),last=''.join(last),
                 participating_left=''.join(sorted(set(''.join(y for x,y,n in outputs)))),
                 participating_right=''.join(sorted(set(''.join(x for x,y,n in outputs)))))
    print(summary,flush=True)
    # Among matching column choices, prefer simple per-position spellings. Avoid symbols used for escaping.
    def optimize(letters,columns):
        # Minimize non-letter exceptions before minimizing number of nonlowercase signs. These are tie breakers.
        score=lambda x:(int(not x.isalpha()),int(not x.islower()),int(x in ".,:|[](){}~+*/"),x)
        rows=sorted(letters,key=score)[:20]
        key=tuple(sum(score(x)[i] for x in rows+list(columns)) for i in (0,1,2))
        return (key,''.join(rows),columns)
    alt=[optimize(y,x) for x,y,n in outputs if '~' not in x+y]
    chosen=min(alt)
    summary['selection']=dict(rows=chosen[1],columns=chosen[2],cost=chosen[0],repair={})
    assert all(ct(x+y)==(1,1,1,1) for x in chosen[1] for y in chosen[2])
    print(summary['selection'])
    write(V25/'exact.json',summary)
    rows=grid(summary['selection']);write(V25/'grid.json',rows);print(rows[0])
    return summary
if __name__=='__main__':
    out=space()
    if 'full' in sys.argv:
        x=check_numbers(check(out['selection']));write(V25/'boundaries.json',x);print(x)
