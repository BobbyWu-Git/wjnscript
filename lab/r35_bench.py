"""Free count for round 35 on the 60 messages and repository of round 34. No model."""
import sys,types,json,itertools
from pathlib import Path
sys.modules.setdefault('guard11',types.SimpleNamespace(wait_room=lambda:None))
from r34_bench import load,ultra as ultra34,cards,flags
from r34_codec import *
from r34_fixture import ROOT,D as D16
from r35_codec import *
from counters import counts
from functools import lru_cache
ct=lru_cache(None)(counts)
D=Path(__file__).parent/'round17'
def add(*v):return [sum(x) for x in zip(*v)]
def tot(lines):return add(*(ct(x) for x in lines)) if lines else [0]*4
def save(n,v):(D/n).write_bytes((json.dumps(v,ensure_ascii=False,indent=1)+'\n').encode())
hist=json.loads((D16/'history.json').read_bytes());b34=json.loads((D16/'book.json').read_bytes())
ix=Index(ROOT,hist[-1]['commit']);nm=Names(ix);deck=load(ix)
p34=json.loads((D16/'pairs.json').read_bytes());c34=json.loads((D16/'cost.json').read_bytes())
log=lambda r:(D16/'logs'/f'{r}.txt').read_text(encoding='utf8')
patch=lambda r:(D16/'diffs'/f'{r}.patch').read_text(encoding='utf8')
G=b34['signs']
# ---- rules, each paid by both desks ------------------------------------------------------------
NAMES='Names: files, functions, a test case after its function. All means the suite. Unless told, the commit is the newest.'
PROSE=VERSION+'. One line: run, ask, fixed, changed, tested, bug, reject, blocked or review. Then files, functions, or a function and its test cases. Also all, patch, log. Reason after a colon. Warnings, doubts and "not tested" in full sentences at the end. The commit is the newest.'
PAIRS=VERSION+''', newest commit.
Write | Not
run clean clock | Run the tests for rill/clean.py, rill/clock.py
ask split_tag nested | Does test_split_tag_nested pass?
tested clean_label ok, split_tag fail nested | test_split_tag_nested failed
bug split_tag: reason. I did not test X. | n.t. X
Also fixed, changed, reject, blocked, review patch, review log, all.'''
EXAMPLES=VERSION+''', newest commit:
run clean clock
ask split_tag nested
tested clean_label ok, split_tag fail nested
bug split_tag: reason. Warnings and doubts in full sentences.
Also fixed, changed, reject, blocked, review patch, review log, run all'''
SIGNS=VERSION+'. '+' '.join(v+k for k,v in G.items())+'. Then files, functions, or a function and its failed or wanted test cases. Bare 交 patch, * suite or log. :reason |warnings, doubts and "not tested" in full sentences. The commit is the newest.'
def ultra_same(row,read=False):
    """The style of round 34's ultra with every convenience of the new form: names, stamp, derived facts."""
    k,r,s,why,n=row
    if k=='order':x='Run tests '+nm.target(s)
    elif k=='question':x=nm.target(s)+' pass?'
    elif k=='done':x='Fixed'+(' '+nm.of[ix.changed[r]] if read else '')
    elif k=='blocked':x=nm.target(s)+' blocked: '+why
    elif k=='reason':x='Changed '+nm.target(s)+': '+why
    elif k=='ruling':x='Reject '+nm.target(s)+': '+why
    elif k=='handoff':x='Review '+('test log' if s=='*' else nm.target(s) if s else 'patch')
    elif k=='finding':x=','.join(nm.of[f] for f,_ in ix.findings(s))+': '+why
    elif k=='test':
        gs=ix.testrows(s);bad=[(f,fs) for f,fs in gs if fs]
        x=('all' if s[0]=='*' else ','.join(nm.of[f] for f,_ in gs))+(' fail only '+', '.join(nm.of[f]+' '+' '.join(nm.case[t][1] for t in fs) for f,fs in bad) if bad else ' pass')
    return x+('. ' if why and n else ' ' if n else '')+n
def main():
    signline=[signs(x,nm,G) for x in deck];wrote=[words(x,nm) for x in deck];seen=[words(x,nm,True) for x in deck]
    other=Names(Index(ROOT,hist[-1]['commit']))
    for x,g,w,v,p in zip(deck,signline,wrote,seen,p34,strict=True):
        for back in (unsigns(x[1],g,other,G),unwords(x[1],w,other),unwords(x[1],v,other)):
            assert back==x and tell(back,other.ix)==p['normal']
        assert not x[4] or all(q.endswith(x[4]) for q in (g,w,v))
    # The stamp rule: every message is about the newest commit announced so far.
    tip='P'
    for x in deck:
        if x[0]=='done':assert x[1]==chr(ord(tip)+1);tip=x[1]
        assert x[1]==tip
    # ---- reads
    files=[git(ROOT,'show',ix.rev['R']+':'+ix.file[t])+'\n' for t in 'ab']
    small_log=digest(log('Z'),nm);assert relog(small_log,nm)==log('Z')
    small_patch=change(ROOT,'T',nm)
    for r in REVS[1:]:assert repatch(change(ROOT,r,nm),ROOT,r,nm)==patch(r)
    big=add(*(x['tokens'] for x in json.loads((D16/'opens.json').read_bytes())));F=add(*(ct(x) for x in files))
    reads=dict(files=F,patch=ct(patch('T')),log=ct(log('Z')),small_patch=ct(small_patch),small_log=ct(small_log),
        only_signatures=add(*(ct(signature(x)) for x in files)))
    assert add(F,reads['patch'],reads['log'])==[z+0 for z in big] or print('files differ by the last newline',add(F,reads['patch'],reads['log']),big)
    bigfiles=add(big,[-a-b for a,b in zip(reads['patch'],reads['log'])]);F=bigfiles
    small=add(F,reads['small_patch'],reads['small_log'])
    zero=[0]*4
    def arm(write,read,rules,names,opened):
        a,b,c,d,e=tot(write),tot(read),[2*z for z in ct(rules)] if rules else zero,names,opened
        t=add(a,b,c,d,e)
        # Astra standard: written once as output, everything read once as input (round 34 rate card).
        return dict(write=a,read=b,rules=c,names=d,opens=e,total=t,credits=(a[0]*1000+(t[0]-a[0])*200)/1e6)
    old=lambda k:[p[k] for p in p34]
    uw=[ultra_same(x) for x in deck];ur=[ultra_same(x,True) for x in deck]
    nameonly=NAMES
    arms={
     'normal':arm(old('normal'),old('normal'),'',zero,big),
     'ultra':arm(old('ultra'),old('ultra'),'',c34['ultra']['names'],big),
     'ultra, small reads':arm(old('ultra'),old('ultra'),'',c34['ultra']['names'],small),
     'ultra, same names, stamp and small reads':arm(uw,ur,nameonly,zero,small),
     'round 34':arm(old('wjn'),old('wjn'),b34['books']['wjn'],c34['wjn']['names'],big),
     'signs, program shows words':arm(signline,seen,SIGNS,zero,small),
     'signs read raw':arm(signline,signline,SIGNS,zero,small),
     'words':arm(wrote,seen,EXAMPLES,zero,small)}
    for k in ('normal','ultra','round 34'):
        ref={'round 34':'wjn'}.get(k,k);assert arms[k]['total']==c34[ref]['all'],(k,arms[k]['total'],c34[ref]['all'])
    # ---- every idea alone, put on round 34
    base=arms['round 34']['total'][0];R=b34['books']['wjn']
    alone={}
    def on(name,write=None,read=None,rules=R,names=c34['wjn']['names'],opened=big):
        write=write or old('wjn');a=arm(write,read or write,rules,names,opened);alone[name]=a['total'][0]-base
    on('log digest',opened=add(F,reads['patch'],reads['small_log']))
    on('changed function instead of patch',opened=add(F,reads['small_patch'],reads['log']))
    on('signatures instead of the two files',opened=add(reads['only_signatures'],reads['patch'],reads['log']))
    W={k:v+' ' for k,v in WORDS.items()}
    w34=[W[x[0]]+q[1:] for x,q in zip(deck,old('wjn'))]
    r=R
    for k,v in G.items():r=r.replace(' '+v+k,'' if v!='>' else ' '+'Words: '+', '.join(WORDS.values()))
    r=r.replace('Sign, commit','Word, commit');on('real words instead of signs',w34,rules=r)
    # stamp: the revision letter leaves each line, commit rows leave the lookup
    st=[q[0]+q[2:].lstrip() if x[0] in('done','handoff') else q[0]+q[2:] for x,q in zip(deck,old('wjn'))]
    rows=[x for x in c34['wjn']['lookup_rows'] if x[0] not in REVS]
    st_read=[q+(ix.changed[x[1]] if x[0]=='done' and '|' not in q else '') if x[0]!='done' else q[0]+ix.changed[x[1]]+q[1:] for x,q in zip(deck,st)]
    on('commit stamped by the program',st,st_read,R.replace('P–Z commits, ','').replace('Sign, commit, targets','Sign, targets. Newest commit'),list(ct('\n'.join(rows))))
    # line number of a finding: the index already knows it
    nl=[q if x[0]!='finding' else q[:2]+''.join(f for f,_ in ix.findings(x[2]))+q[q.index(' '):] for x,q in zip(deck,old('wjn'))]
    on('line number from the index',nl,rules=R.replace(' Findings use function then line.',''))
    # real names with the round 34 signs and commit letters
    rn=[g[0]+x[1]+(' ' if len(g)>1 and g[1]!='|' else '')+g[1:] for x,g in zip(deck,signline)]
    rn_read=[a if x[0]!='done' else a[:2]+' '+nm.of[ix.changed[x[1]]]+a[2:] for x,a in zip(deck,rn)]
    commits=[x+' '+ix.rows[x] for x in REVS]
    on('real names instead of the table',rn,rn_read,'P–Z commits. '+' '.join(v+k for k,v in G.items())+'. Then files, functions, or a function and its failed or wanted test cases. Bare 交 patch, * suite or log. :reason |verbatim.',list(ct('\n'.join(commits))))
    on('version in the rules',rules=VERSION+'. '+R)
    opened=[x for x in deck if x[4].startswith(('I am unsure','I did not test'))]
    on('? on every open spot, echoed once',[('?' if x in opened else '')+q for x,q in zip(deck,old('wjn'))]+['? '+x[4] for x in opened],rules=R+' ? open, repeat it.')
    on('body or signature sign on each fix',[q+(' body' if x[0]=='done' and not x[4] else '') for x,q in zip(deck,old('wjn'))],rules=R+' body: callers need no second look.')
    # ---- ladder: one after another, ending exactly at the word form
    lad=[('Round 34',arms['round 34']['total'][0])]
    lad.append(('First result, not the whole log',arm(old('wjn'),old('wjn'),R,c34['wjn']['names'],add(F,reads['patch'],reads['small_log']))['total'][0]))
    lad.append(('Changed function, not the patch',arm(old('wjn'),old('wjn'),R,c34['wjn']['names'],small)['total'][0]))
    lad.append(('Commit stamped by the program',arm(st,st_read,R.replace('P–Z commits, ','').replace('Sign, commit, targets','Sign, targets. Newest commit'),list(ct('\n'.join(rows))),small)['total'][0]))
    lad.append(('Real names, no table to look up',arm(signline,[g if x[0]!='done' else g[0]+nm.of[ix.changed[x[1]]]+g[1:] for x,g in zip(deck,signline)],SIGNS.replace(VERSION+'. ',''),zero,small)['total'][0]))
    lad.append(('Real words, no signs',arm(wrote,seen,EXAMPLES.replace(VERSION+', newest','Newest'),zero,small)['total'][0]))
    lad.append(('Version in the rules',arms['words']['total'][0]))
    teach={k:ct(v) for k,v in dict(prose=PROSE,examples=EXAMPLES,write_not=PAIRS,signs=SIGNS,round34=R,rival=NAMES).items()}
    logs={r:dict(full=ct(log(r)),short=ct(digest(log(r),nm)),failed=log(r).count(' ... FAIL')) for r in REVS}
    patches={r:dict(full=ct(patch(r)),short=ct(change(ROOT,r,nm))) for r in REVS[1:]}
    # finding location: what it would cost to show file and line to every reader as well
    loc=[v if x[0]!='finding' else v.replace(': ',' '+','.join(nm.of[ix.fn[f][0]]+'.py:'+l for f,l in ix.findings(x[2]))+': ',1) for x,v in zip(deck,seen)]
    extra=dict(show_file_and_line=tot(loc)[0]-tot(seen)[0],reasons_and_notices_once=tot([y for x in deck for y in x[3:5] if y])[0])
    side={}
    import ast
    for f in ('r34_codec.py','r34_bench.py','context_real.py','r10_run.py'):
        src=(D.parent/f).read_text(encoding='utf8');fs=[ast.get_source_segment(src,n) for n in ast.walk(ast.parse(src)) if isinstance(n,ast.FunctionDef)]
        sizes=sorted(ct(x)[0] for x in fs);side[f]=dict(whole=ct(src)[0],signatures=ct(signature(src))[0],functions=len(fs),middle_function=sizes[len(sizes)//2])
    save('side.json',side);print(side)
    singles={w:ct(' '+w) for w in ()}|{w:ct(w) for w in WORDS.values()}
    save('cost.json',arms);save('alone.json',alone);save('ladder.json',lad);save('reads.json',dict(main=reads,logs=logs,patches=patches));save('teach.json',teach);save('extra.json',extra|dict(word_tokens=singles))
    save('book.json',dict(version=VERSION,anchor=b34['anchor'],signs=G,words=WORDS,rules=dict(words=EXAMPLES,signs=SIGNS,rival=NAMES,prose=PROSE,write_not=PAIRS)))
    save('pairs.json',[dict(number=i,stamp=ix.history[list(ix.rev).index(x[1])],kind=x[0],signs=g,wrote=w,seen=v,ultra_same=u,ultra_same_wrote=uw[i-1],ultra=p['ultra'],normal=p['normal']) for i,(x,g,w,v,u,p) in enumerate(zip(deck,signline,wrote,seen,ur,p34),1)])
    for k,v in arms.items():print(f"{k:42}",*(v[z][0] for z in('write','read','rules','names','opens','total')),v['total'],round(v['credits'],3))
    print(json.dumps(alone,indent=0));print(lad);print(teach);print(reads);print(extra,singles)
    print(small_log,'\n--\n'+small_patch,'\n--\n'+digest(log('P'),nm));print({r:(v['full'][0],v['short'][0],v['failed']) for r,v in logs.items()});print({r:(v['full'][0],v['short'][0]) for r,v in patches.items()})
if __name__=='__main__':main()
