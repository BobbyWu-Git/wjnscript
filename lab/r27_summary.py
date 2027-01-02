"""One tabulation after the last reader and all blind judgements. Unavailable remains unavailable."""
from r27_grade import *
import statistics,math
from r8_report import save
from r11_floor import TYPES
def ids(rows):
    return {(x['conv'],x['turn']):x for x in rows}
def key(r):return r['conv'],r['turn']
def full(stage):
    doc=get(D/stage/'graded.json')
    arms=get_arms(stage)
    groups={a['id']:ids(v for v in doc['rows'] if v['arm']==a['id']) for a in arms}
    return doc,arms,groups
def stats(stage):
    doc,arms,g=full(stage);table=[]
    for a in arms:
        k=a['id'];r=g[k];covered=len(r)
        pair=sorted(set(r)&set(g['normal'])&set(g['ultra']))
        charge=Counter()
        for x in r.values():charge.update(x['bill'])
        used=list(r.values())
        def field(name):return [sum(x[name][i] for x in used) for i in range(4)]
        w=field('write');y=field('read');t=field('both')
        def both(q,i):return sum(g[q][z]['both'][i] for z in pair)
        rel=[both(k,i)/max(1,both('ultra',i)) for i in range(4)]
        accuracy={u:sum(g[u][z]['verdict']=='Y' for z in pair) for u in (k,'normal','ultra')}
        ok=sum(m['verdict']=='Y' for m in used)
        unknown=sum(m['verdict']=='?' for m in used)
        score=(96-ok)/96+rel[0]*.2 if pair else 10
        book=2*a['tokens'][0]+(ct(control(k))[0] if a['family']=='control' else 0)
        diff=both('ultra',0)-both(k,0)
        record=dict(id=k,family=a['family'],source=a['source'],size=a['size'],covered=covered,paired=len(pair),tokens=t,write=w,read=y,ok=ok,missing=96-covered,ungraded=unknown,
          exact=sum(x['exact'] for x in used),ratio=rel,relative=rel[0],worst=max(rel),without_cl=max(rel[i] for i in (0,2,3)),normal=accuracy['normal'],ultra=accuracy['ultra'],pairedRight=accuracy[k],score=score,book=book,
          payoff=math.ceil(book*len(pair)/diff) if diff>0 else None,totals=dict(charge),
          gate=len(pair)==96 and not unknown and rel[0]<=.70 and accuracy[k]>=accuracy['normal'] and not any(x['verdict']=='W' for x in used))
        table.append(record)
    best=[]
    for v in sorted(table,key=lambda a:(a['score'],a['relative'],a['id'])):
        if v['family']=='control' or not v['paired'] or v['family'] in [x['family'] for x in best]:continue
        best.append(v)
        if len(best)==4:break
    return table,best
def valuable(r,g):
    # Predeclare a costly send as at least 125% of the same ultra traffic or at least 60 new tokens.
    v=g['ultra'].get(key(r))
    return r['both'][0]>=60 or v and r['both'][0]>=1.25*v['both'][0]
def issues(stage,leaders):
    doc,arms,g=full(stage)
    items=[]
    for name in leaders:
        for r in g[name].values():
            expensive=valuable(r,g)
            if r['verdict']!='Y' or expensive:
                items.append(dict(id=name,conv=r['conv'],turn=r['turn'],kind=r['kind'],grade=r['verdict'],cost=r['both'][0],expensive=bool(expensive),
                       source=r['reference'],wire=r['wire'],reply=r['received'],fact_input=r['facts']))
    return items
def summarize(stage):
    table,top=stats(stage);leaders=[x['id'] for x in top]
    p=D/stage
    if not leaders:raise ValueError("no evaluated arm")
    write(p/'scores.json',dict(table=table,leaders=leaders))
    review=issues(stage,leaders)
    write(p/'inspect.json',review)
    body=['# Ordinary exchange '+stage.upper(),'','| Arm | Source | Book signs | Available | Wrote | Read | Both | Share of ultra¹ | Worst | No cl100k | Right | Exact | Unknown grades | Book² | Payback | Visible³ | Actual client | Credits |',
         '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for t in table:
        q=t['totals'];c=t['covered']
        body.append('| '+' | '.join(map(str,[t['id'],t['source'],t['size'],f'{c}/96',t['write'][0],t['read'][0],t['tokens'][0],
              *([f"{t[k]:.2%}" for k in ('relative','worst','without_cl')] if t['paired'] else ['—']*3),t['ok'],t['exact'],t['ungraded'],t['book'],t['payoff'] if t['payoff']!=None else '—',
              q.get('visible','—'),q.get('cli','unknown'),round(q['credits'],3) if 'credits' in q else 'unknown']))+' |')
    body+=['','¹ Ratios are only for complete matched arm, normal and ultra turns. Totals show all returned pairs. Missing pages and incomplete grades cannot qualify for a new test. An unavailable grade is never credited. Exact measures the entire English reference including separately carried notices. Available counts complete calls and can include a reader with wrong framing.','',
      '² One book at each desk plus the control instruction if used. The payback is a projection against the ultra payload with no charge for the rival book. It assumes a constant mix and one-time setup. The actual visible prompt totals include book repetitions and the long reader account.','',
      '³ Measured o200k prompt and response text. Cloud usage fields are zero and cannot establish the platform bill. Only metered nonzero client totals include internal wrapper, cache and reasoning counts. Grading belongs to study overhead.','',
      'The population order was frozen before writing. Selection considers missing coverage, semantic errors and the paired o200k ratio. Score is (96 − right) / 96 + 0.2 × ratio. One winner per design family. Selection alone never certifies an accuracy gain.','',
      'Selected families: '+', '.join(leaders)+'.','',
      f'Audit file contains {len(review)} items. Inspect every incorrect or unknown reading plus messages at least 25% costlier than the same ultra line or at least 60 tokens.','',
      '[Four counters and client details](scores.json) · [Original assignments](manifest.json) · [All scored items](graded.json) · [Review](inspect.json)']
    save(p/'TABLE.md','\n'.join(body))
    print(stage,leaders,'cases to inspect',len(review),Counter(x['grade'] for x in review))
    for x in table:
        print(x['id'],x['covered'],x['ok'],x['ungraded'],x['tokens'][0],round(x['relative'],3),x['exact'])
if __name__=='__main__':summarize(sys.argv[1])
