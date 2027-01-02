"""All pricing is local. Four renderings of exactly the same frozen synthetic event rows."""
from r34_codec import *
from r34_fixture import D,ROOT,git as fixture_git,save
from collections import Counter,defaultdict
from functools import lru_cache
from counters import counts
from guard11 import wait_room
ct=lru_cache(None)(counts)
STYLES=['normal','ultra','short','wjn']
SYMS={'order':['查','>','跑','run','▶','→','exec','試'],'question':['問','?','か','吗','ask','¿'],'done':['完','+','済','끝','✓','fix','done'],'blocked':['止','#','障','×','block','停','!'],'test':['測','=','验','表','✓','test','試','%'],'finding':['誤','!','警','错','bug','※','見'],'reason':['改','~','因','why','Δ','修'],'handoff':['交','@','渡','→','다','pass','送'],'ruling':['否','-','反','別','reject','却','×']}
def get(p):return json.loads(Path(p).read_bytes())
def flags(ix,letter):
    log=(D/'logs'/(letter+'.txt')).read_text(encoding='utf8')
    hits=dict(re.findall(r'^(test_\w+) \(.*?\) \.\.\. (ok|FAIL)$',log,re.M))
    assert len(hits)==30 and set(hits)==set(ix.test.values())
    return {k:sum(1<<j for j,t in enumerate(ix.ids(k)) if hits[ix.rows[t]]=='FAIL') for k in LET}
def load(ix):
    deck=[]
    for line in (D/'scenario.txt').read_text(encoding='utf8').splitlines():
        x,_,notice=line.partition('|')
        k,r,*args=x.split(' ',3)
        s,why=(args+['',''])[:2]
        if k=='test':
            m=flags(ix,r)
            digits=''.join(str(m[t]) for t in (LET if s=='*' else s))
            s+=digits if int(digits) else '0'
        deck.append((k,r,s,why,notice))
    assert len(deck)==60 and Counter(row[0] for row in deck)=={k:v['sample'] for k,v in get(D/'mix.json')['kinds'].items()}
    return deck
def choose(deck):
    table=[];opts={}
    for kind,alphabet in SYMS.items():
        group=[x for x in deck if x[0]==kind];ranks=[]
        for i,g in enumerate(alphabet):
            costs=ct(g)
            examples=[signal(*row,{kind:g}) for row in group]
            summed=list(map(sum,zip(*(ct(x) for x in examples))))
            eligible=all(costs[j]==1 for j in [0,2,3])
            new=[summed[j] for j in [0,2,3]]
            if eligible:ranks.append(((max(new),sum(new),i),g))
            table.append(dict(kind=kind,sign=g,bare=costs,lines=summed,eligible=eligible))
        opts[kind]=sorted(ranks)
    # Assign distinct signs jointly even when the cheapest one appears in two candidate pools.
    best=None
    def visit(i,used,score):
        nonlocal best
        if best and score>=best[0]:return
        if i==len(opts):best=(score,used);return
        k=list(opts)[i]
        for cost,g in opts[k]:
            if g in used.values():continue
            visit(i+1,{**used,k:g},tuple(a+b for a,b in zip(score,cost)))
    visit(0,{},(0,0,0))
    for v in table:v['won']=v['sign']==best[1][v['kind']]
    save(D/'signs.json',table)
    return best[1]
def ultra(row,ix,short):
    k,r,s,why,n=row
    name=lambda x:x if short else ix.rows[x]
    commit=name(r)
    def target(s):
        if s=='*':return 'all'
        return ','.join(name(t) for t in ix.scopes(s))
    if k=='order':x='Run '+('' if s[0].isdigit() else 'tests ')+target(s)+' '+commit
    elif k=='question':x=f'{target(s)} pass {commit}?'
    elif k=='done':
        key=ix.changed[r];x='Fixed '+name(key)+' '+commit
    elif k=='blocked':x=f'{target(s)} {commit} blocked: {why}'
    elif k=='reason':x=f'Changed {target(s)} {commit}: {why}'
    elif k=='ruling':x=f'Reject {target(s)} {commit}: {why}'
    elif k=='handoff':
        obj='test log' if s=='*' else (target(s) if s else 'patch')
        x=f'Review {obj} {commit}'
    elif k=='finding':
        groups=groupby(ix.findings(s),key=lambda z:ix.fn[z[0]][0])
        places=','.join(name(file)+':'+','.join(line+' '+name(t) for t,line in items) for file,items in groups)
        x=f'{commit} {places}: {why}'
    elif k=='test':
        groups=ix.testrows(s);fails=[name(t) for _,fs in groups for t in fs]
        label='all' if s.startswith('*') else ','.join(name(t) for t,_ in groups)
        x=f'{commit} {label} '+('fail only '+','.join(fails) if fails else 'pass')
    else:raise ValueError(k)
    return x+(' '+n if n else '')
def cards(ix,rows,style):
    """Smallest unique names needed to expand this stream. No alias table in normal or long ultra."""
    seen=set();result=[];repeated=0;recorded=set();locations=set()
    for k,r,s,w,n in rows:
        need=[r]
        if k=='test':
            for t,fs in ix.testrows(s):
                if not s.startswith('*'):need.append(t)
                need.extend(fs)
        elif k=='finding':
            for t,line in ix.findings(s):
                need.extend([t,ix.fn[t][0]])
                locations.add(t)
        elif k=='done':
            t=ix.changed[r];need.extend([t,ix.fn[t][0]])
        elif s and s!='*':need.extend(ix.scopes(s))
        refs=[]
        for t in dict.fromkeys(need):
            if style=='normal':continue
            if style=='ultra':
                if k!='done' or t!=ix.fn[ix.changed[r]][0]:continue
                item=ix.rows[t]
            else:
                item=t+' '+ix.rows[t]+(' '+ix.fn[t][0] if t in ix.fn else '')
                if t==r and k=='done' and style=='wjn':item+=' '+ix.changed[r]
            refs.append(item)
            # A prior finding already names both the function and its file in long ultra.
            if style=='ultra' and k=='done' and ix.changed[r] in locations:continue
            # A done row already contains both the commit ID and its changed symbol.
            # A subsequent request for the same revision is served from that row.
            if style=='wjn' and t in ix.rev:
                if t in recorded:
                    if k=='done' and item not in seen:raise ValueError('change missing from cached revision')
                    continue
                recorded.add(t)
            if item not in seen:seen.add(item);result.append(item)
        if refs:repeated+=ct('\n'.join(refs))[0]
    return result,repeated
def measure(artifacts,styles,books,deck,ix):
    evidence=[dict(name=k,tokens=ct(s)) for k,s in artifacts.items()]
    save(D/'opens.json',evidence)
    shared=list(map(sum,zip(*(v['tokens'] for v in evidence))))
    results={};breakdown={}
    for k,lines in styles.items():
        # Separate sends, no artificial joins or free punctuation between them.
        write=list(map(sum,zip(*(ct(x) for x in lines))))
        setup=[2*v for v in ct(books[k])]
        cards_read,uncached=cards(ix,deck,k)
        mapping=list(ct('\n'.join(cards_read)))
        bare=[2*x for x in write]
        hot=[a+b for a,b in zip(bare,setup)]
        cold=[a+b for a,b in zip(hot,mapping)]
        total=[a+b for a,b in zip(cold,shared)]
        whole=[a+' '+b+(' '+ix.fn[a][0] if a in ix.fn else '')+(' '+ix.changed[a] if a in ix.changed and k=='wjn' else '') for a,b in ix.rows.items()]
        entire=ct('\n'.join(whole))[0] if k in ('short','wjn') else mapping[0]
        results[k]=dict(full_index=entire,all_index=hot[0]+shared[0]+entire,wrote=write,read=write,both=bare,rules=setup,ready=hot,names=mapping,cold=cold,open=shared,all=total,
            names_each=uncached,all_each=hot[0]+shared[0]+uncached,lookup_rows=cards_read,credits=(write[0]*1200+(setup[0]+mapping[0]+shared[0])*200)/1e6)
        breakdown[k]={tag:sum(2*ct(l)[0] for r,l in zip(deck,lines) if r[0]==tag) for tag in SYMS}
    save(D/'cost.json',results);save(D/'by-kind.json',breakdown)
    for k,v in results.items():print(k,[v[z][0] for z in ['wrote','both','rules','ready','names','cold','open','all']],v['all_each'],v['credits'])
def run():
    wait_room()
    tip=get(D/'history.json')[-1]['commit'];ix=Index(ROOT,tip)
    other=Index(ROOT,tip)
    assert vars(ix)==vars(other)
    deck=load(ix);signs=choose(deck);print(signs)
    ids='Local index at shared revision. P–Z commits, A–J functions, a–f files, 01–30 tests in source order. * all.'
    instructions=ids+' '+ ' '.join(v+k for k,v in signs.items())+'. Sign, commit, targets. Run tests or ask if passing. Done derives fix from diff. Findings use function then line. Reject current behavior. Handoff reviews files, bare patch, * full log. Test digits per function mark failures by 1/2/4 in source order. 0 all pass. Space gives reason. | verbatim.'
    books=dict(normal='',ultra='',short=ids,wjn=instructions)
    save(D/'book.json',dict(anchor=tip,signs=signs,books=books))
    styles={k:[] for k in STYLES};pairs=[]
    for i,row in enumerate(deck,1):
        w=signal(*row,signs)
        parsed=unpack(w,signs,other)
        assert parsed==row
        plain=tell(parsed,other)
        assert encode(plain,signs,ix)==w
        if row[0]=='test':
            for t,fs in ix.testrows(row[2]):assert sum(1<<ix.ids(t).index(x) for x in fs)==flags(ix,row[1])[t]
        out=dict(wjn=w,normal=plain,ultra=ultra(row,ix,False),short=ultra(row,ix,True))
        for k,v in out.items():
            assert v.endswith(row[-1])
            styles[k].append(v)
        pairs.append(dict(number=i,kind=row[0],**out))
    save(D/'pairs.json',pairs)
    artifacts={}
    for k,r,s,w,n in deck:
        if k!='handoff':continue
        if s=='*':artifacts[r+' test log']=(D/'logs'/f'{r}.txt').read_text(encoding='utf8')
        elif not s:artifacts[r+' patch']=(D/'diffs'/f'{r}.patch').read_text(encoding='utf8')
        else:
            for t in s:
                p=ix.file[t]
                artifacts[r+' '+p]=fixture_git('show',ix.rev[r]+':'+p)
    measure(artifacts,styles,books,deck,ix)
    print('PASS',len(pairs),'canonical pairs;',sum(bool(r[-1]) for r in deck),'protected lines')
if __name__=='__main__':run()
