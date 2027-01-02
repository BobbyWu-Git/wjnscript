"""Second count and damage test for round 35. Imports the codec, never the bench."""
import json,re,itertools,random
from pathlib import Path
from r34_codec import Index,tell,git,REVS
from r34_fixture import ROOT,git as raw
from r35_codec import *
from counters import counts
D=Path(__file__).parent/'round17';D16=D.parent/'round16'
J=lambda p:json.loads(Path(p).read_bytes())
P=J(D/'pairs.json');old=J(D16/'pairs.json');C=J(D/'cost.json');book=J(D/'book.json');nm=Names(Index(ROOT,book['anchor']));ix=nm.ix;g=book['signs']
rev={h:r for r,h in zip(ix.rev,ix.history)}
assert len(P)==60
for a,b in zip(P,old,strict=True):
    r=rev[a['stamp']]
    rows=[unsigns(r,a['signs'],nm,g),unwords(r,a['wrote'],nm),unwords(r,a['seen'],nm)]
    assert rows[0]==rows[1]==rows[2] and tell(rows[0],ix)==a['normal']==b['normal'] and a['ultra']==b['ultra']
    n=rows[0][4]
    assert all(a[k].endswith(n) for k in('signs','wrote','seen','ultra_same'))
# Recount every arm from the stored lines.
S=lambda xs:[sum(c) for c in zip(*(counts(x) for x in xs))]
reads={'big':S([raw('show',ix.rev['R']+':'+f) for f in('rill/clean.py','rill/clock.py')]+[(D16/'diffs/T.patch').read_text(encoding='utf8'),(D16/'logs/Z.txt').read_text(encoding='utf8')])}
reads['small']=S([raw('show',ix.rev['R']+':'+f) for f in('rill/clean.py','rill/clock.py')]+[change(ROOT,'T',nm),digest((D16/'logs/Z.txt').read_text(encoding='utf8'),nm)])
col=lambda k:S([p[k] for p in P])
R=book['rules'];z=[0]*4;w=lambda s:[2*x for x in counts(s)]
def same(name,*parts):
    t=[sum(x) for x in zip(*parts)];assert t==C[name]['total'],(name,t,C[name]['total']);return t[0]
print({n:same(n,*p) for n,p in {
 'normal':(col('normal'),col('normal'),reads['big']),
 'ultra':(col('ultra'),col('ultra'),reads['big']),
 'ultra, small reads':(col('ultra'),col('ultra'),reads['small']),
 'ultra, same names, stamp and small reads':(col('ultra_same_wrote'),col('ultra_same'),w(R['rival']),reads['small']),
 'signs, program shows words':(col('signs'),col('seen'),w(R['signs']),reads['small']),
 'words':(col('wrote'),col('seen'),w(R['words']),reads['small'])}.items()})
# Damage: drop, double or swap any word, or put in any other known word. Refused, or visibly another event.
random.seed(35);vocab=sorted(set(nm.id)|{c for _,c in nm.caseid}|RESERVED);tried=refused=other=hidden=0
for a in P:
    r=rev[a['stamp']];base=unwords(r,a['wrote'],nm);head,sep,tail=a['wrote'].partition(': ')
    if not sep:head,sep,tail=a['wrote'].partition('. ')
    t=head.split(' ');bad=set()
    for i in range(len(t)):
        bad|={' '.join(t[:i]+t[i+1:]),' '.join(t[:i+1]+t[i:])}|{' '.join(t[:i]+[v+(',' if t[i].endswith(',') else '')]+t[i+1:]) for v in vocab}
        if i:bad.add(' '.join(t[:i-1]+[t[i],t[i-1]]+t[i+1:]))
    for b in bad-{head}:
        tried+=1
        try:x=unwords(r,b+sep+tail,nm)
        except (KeyError,ValueError,IndexError,TypeError):refused+=1;continue
        if x==base:hidden+=1;print('SAME EVENT',a['wrote'],'<-',b)
        else:other+=1
# The messages Astra really wrote: accepted as sent, and the same damage done to them.
from r35_codec import tidy
real=0;rt=rr=ro=rh=0;seenbad=set()
for rep in (1,2,3):
    ans=J(D/'test'/'runs'/f'write-wjn-{rep}.json')['answer'][-1]
    L=[re.sub(r'^\d+\. ','',l) for l in ans.splitlines()];assert len(L)==60
    for a,l in zip(P,L):
        r=rev[a['stamp']];base=unwords(r,a['wrote'],nm)
        assert unwords(r,l,nm)==base and tidy(l) in (a['wrote'],a['seen']);real+=1
        if (l,r) in seenbad:continue
        seenbad.add((l,r));head,sep,tail=l.partition(': ')
        if not sep:head,sep,tail=l.partition('. ')
        t=head.split(' ');bad=set()
        for i in range(len(t)):
            bad|={' '.join(t[:i]+t[i+1:]),' '.join(t[:i+1]+t[i:])}|{' '.join(t[:i]+[v+(',' if t[i].endswith(',') else '')]+t[i+1:]) for v in vocab}
            if i:bad.add(' '.join(t[:i-1]+[t[i],t[i-1]]+t[i+1:]))
        lines={b+sep+tail for b in bad-{head}}
        # Punctuation: a second period, a lost colon, comma or space, a comma in the wrong place, `ok` lost once.
        lines|={l+'.',l+' .',l.replace(': ',' ',1),l.replace(': ',':',1),l.replace(', ',' ',1),l.replace(', ',',',1),l.replace(' ok, ',', ',1),l+',',l.replace('. ','.. ',1)}
        for b in lines-{l}:
            if tidy(b)==tidy(l) and b.rstrip('.')==l.rstrip('.') and not b.endswith('..'):continue
            rt+=1
            try:x=unwords(r,b,nm)
            except (KeyError,ValueError,IndexError,TypeError):rr+=1;continue
            if x==base:rh+=1;print('SAME EVENT',repr(l),'<-',repr(b))
            else:ro+=1
# A warning cut off cleanly after its reason. No reader can see that from the line alone.
cut_period=cut_plain=n_notice=0
for a in P:
    r=rev[a['stamp']];n=unwords(r,a['wrote'],nm)[4]
    if not n:continue
    n_notice+=1;c=a['wrote'][:-len(n)].rstrip()
    for q,which in ((c,'p'),(c[:-1],'n')):
        try:unwords(r,q,nm)
        except (KeyError,ValueError,IndexError,TypeError):continue
        if which=='p':cut_period+=1
        else:cut_plain+=1
# Round 34 lines must not pass as round 35.
mixed=0
for b in old:
    for f in (lambda s:unwords('P',s,nm),lambda s:unsigns('P',s,nm,g)):
        try:f(b['wjn'])
        except (KeyError,ValueError,IndexError,TypeError):continue
        mixed+=1;print('MIXED',b['wjn'])
# A wrong stamp is caught for fixes and test reports by the diff and the saved run.
for r in REVS[1:]:assert repatch(change(ROOT,r,nm),ROOT,r,nm)==(D16/'diffs'/f'{r}.patch').read_text(encoding='utf8')
Z=(D16/'logs/Z.txt').read_text(encoding='utf8');assert relog(digest(Z,nm),nm)==Z
fails=0
for r in REVS:
    L=(D16/'logs'/f'{r}.txt').read_text(encoding='utf8');d=digest(L,nm)
    got={'test_'+x.split(':')[0].replace(' ','_',1) for x in d.split('\n')[1:]}
    assert got==set(re.findall(r'^FAIL: (\S+)',L,re.M));fails+=len(got)
out=dict(messages=60,forms=3,damaged=tried,refused=refused,other_event=other,same_event=hidden,round34_lines_accepted=mixed,patches_rebuilt=10,passing_log_byte_exact=True,failures_named_in_short_logs=fails)
out|=dict(real_messages_accepted=real,real_damaged=rt,real_refused=rr,real_other_event=ro,real_same_event=rh,messages_with_warning=n_notice,cut_warning_accepted_with_period=cut_period,cut_warning_accepted_without_period=cut_plain)
(D/'audit.json').write_bytes((json.dumps(out,indent=1)+'\n').encode());print(out)
