"""Score the small test. Reading: letters against the frozen answers. Writing: the same fact check for every form,
plus the program's own reader for WJNscript. Every flagged line is printed for a look by eye."""
import json,re,statistics as st,sys
from pathlib import Path
from r35_test_data import questions,facts,deck,ix,nm,D,F,FILES,build
from r35_codec import unwords
from r34_codec import LET
from counters import counts
FORMS=['normal','ultra','helped','wjn'];Q=questions()
CASES={c for _,c in nm.caseid}
def mentions(t):
    """Functions, files and (function, case) pairs named in a line. Accepts long and short names."""
    fn=set();files=set();cs=set();cur=None
    t=re.sub(r'rill/(\w+)\.py',lambda m:' '+m[1]+' ',t)
    for w in re.findall(r'\w+',t.lower()):
        if w.startswith('test_'):
            for f in F:
                if w=='test_'+f:fn.add(f);cur=f
                elif w.startswith('test_'+f+'_') and w[len(f)+6:] in CASES:cs.add((f,w[len(f)+6:]));fn.add(f)
        elif w in F:fn.add(w);cur=w
        elif w in FILES:files.add(w)
        elif cur and w in CASES and (nm.id[cur],w) in nm.caseid:cs.add((cur,w))
        else:
            for f in F:
                if w.startswith(f+'_') and w[len(f)+1:] in CASES:cs.add((f,w[len(f)+1:]));fn.add(f)
    return fn,files,cs
KEY=dict(order=r'\brun|\btest',question=r'\?|\bask|whether',done=r'fix|repair',blocked=r'block|cannot|stuck',reason=r'chang|alter|because',handoff=r'review',ruling=r'reject|not accept|unaccept|refus|not acceptable',finding='',test=r'pass|fail|\bok\b')
def check(i,line,form):
    k,rev,s,why,n=deck[i-1];bad=[];low=line.lower()
    body=line[:-len(n)] if n and line.endswith(n) else line
    if n and not line.endswith(n):bad.append('notice not word for word')
    fn,files,cs=mentions(body.split(': ')[0] if form=='wjn' else body)
    if form in('normal','ultra') and ix.rev[rev] not in line:bad.append('commit missing')
    if form in('helped','wjn') and re.search(r'\b[0-9a-f]{8}\b',line):bad.append('commit written although told not to')
    if not re.search(KEY[k],low):bad.append('kind unclear')
    if k=='test':
        gs=ix.testrows(s);want={(nm.of[f],nm.case[t][1]) for f,fs in gs for t in fs}
        if s[0]=='*':
            if not re.search(r'\ball\b|entire|suite',low):bad.append('suite missing')
        elif {nm.of[f] for f,_ in gs}-fn:bad.append('tested function missing')
        # the words named as passed, if any, are not failures
        if cs!=want:bad.append(f'cases {sorted(cs)} not {sorted(want)}')
        if not want and re.search(r'\bfail(ed|s)?\b',low) and not re.search(r'no (tests? )?fail|none|0 fail',low):bad.append('pass told as failure')
    elif s=='*':
        if not re.search(r'\ball\b|entire|suite|complete|full|log',low):bad.append('target missing')
    elif s and s[0].isdigit():
        want={(nm.of[nm.case[t][0]],nm.case[t][1]) for t in s.split(',')}
        if cs!=want:bad.append(f'cases {sorted(cs)} not {sorted(want)}')
    elif s and s[0].islower():
        if files!={nm.of[x] for x in s}:bad.append(f'files {sorted(files)}')
    else:
        want={nm.of[ix.changed[rev]]} if k=='done' else {nm.of[f] for f,_ in ix.findings(s)} if k=='finding' else {nm.of[x] for x in s}
        if s or k=='done':
            if not (k=='done' and form=='wjn' and not fn) and fn!=want:bad.append(f'functions {sorted(fn)} not {sorted(want)}')
        elif 'patch' not in low:bad.append('patch missing')
    if why:
        w=[x for x in re.findall(r'\w+',why.lower()) if len(x)>3];hit=sum(x[:5] in low for x in w)
        if hit<.7*len(w):bad.append(f'cause thin {hit}/{len(w)}')
        for neg in ('never','only'):
            if neg in why and neg not in low:bad.append(neg+' lost')
    return bad
def lines(ans):
    got={}
    for l in ans.splitlines():
        m=re.match(r'\s*(\d+)[.)]\s*(.*\S)',l)
        if m:got[int(m[1])]=m[2]
    return got
def main(show=True):
    rows=[];flag=[]
    pr=build();vis={k:counts(v)[0] for k,v in pr.items()}
    for p in sorted([*(D/'runs').glob('*-?.json'),*(D/'runs').glob('*-?.failed')]):
        r=json.JSONDecoder().raw_decode(p.read_text(encoding='utf8'))[0]
        if not r['usage'] or not r['answer']:continue
        side,form,rep=r['name'].split('-');u=r['usage'];a=r['answer'][-1]
        x=dict(side=side,form=form,rep=int(rep),input=u['input_tokens'],cached=u['cached_input_tokens'],visible=u['output_tokens']-u['reasoning_output_tokens'],thinking=u['reasoning_output_tokens'],seconds=r['seconds'],base=u['input_tokens']-vis[f'{side}-{form}'])
        if side=='read':
            got=dict((int(n),l) for n,l in re.findall(r'(\d+)\s*([A-D])\b',a));wrong=[q['number'] for q in Q if got.get(q['number'])!=q['right']]
        else:
            got=lines(a);wrong=[];x['refused']=0
            for i in range(1,61):
                l=got.get(i,'');b=check(i,l,form) if l else ['no message']
                if form=='wjn':
                    # Form, apart from facts: does our program read exactly this event from the line as sent?
                    try:ok=unwords(deck[i-1][1],l,nm)==deck[i-1]
                    except (KeyError,ValueError,IndexError,TypeError):ok=False
                    if not ok:x['refused']+=1;x.setdefault('form_slips',[]).append(i)
                if b:wrong.append(i);flag.append((r['name'],i,'; '.join(b),l))
            x['message_tokens']=sum(counts(l)[0] for l in got.values())
        x['wrong']=wrong;rows.append(x)
    for x in sorted(rows,key=lambda x:(x['side'],FORMS.index(x['form']),x['rep'])):print(x)
    if show:
        for f in flag:print(*f,sep=' | ')
    (D/'score.json').write_bytes((json.dumps(rows,indent=1)+'\n').encode())
    return rows
if __name__=='__main__':main()
