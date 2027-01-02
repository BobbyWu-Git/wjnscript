"""WJNscript round 35. Real names from the repository index, the commit stamped by the program, short reads.

Two forms of one event: signs (`=clean_label tab newline,split_tag nested`) and words
(`tested clean_label fail tab newline, split_tag fail nested`). The program always shows the reader words.
A message travels as (stamp, line). The stamp is the full commit and is never shown to a model."""
import re,difflib,subprocess
from r34_codec import Index,LET,git
VERSION='WJN35'
WORDS=dict(order='run',question='ask',done='fixed',blocked='blocked',test='tested',finding='bug',reason='changed',handoff='review',ruling='reject')
KIND={v:k for k,v in WORDS.items()}
WHY={'blocked','finding','reason','ruling'}
RESERVED=set(WORDS.values())|{'all','ok','fail','patch','log'}
class Names:
    """Short real names out of the round 34 index. Anything ambiguous is refused, never guessed."""
    def __init__(self,ix):
        self.ix=ix;self.of={}
        for k,p in ix.file.items():
            if k in 'abcde':self.of[k]=p.split('/')[-1].removesuffix('.py')
        for k,(_,f) in ix.fn.items():self.of[k]=f
        self.case={}
        for i,(t,full) in enumerate(ix.test.items()):
            f=ix.fn[LET[i//3]][1];self.case[t]=(LET[i//3],full.removeprefix('test_'+f+'_'))
        tops=list(self.of.values())
        assert len(set(tops))==len(tops) and not RESERVED&set(tops)
        self.id={v:k for k,v in self.of.items()}
        self.caseid={v:k for k,v in self.case.items()}
        assert len(self.caseid)==30 and not RESERVED&{c for _,c in self.caseid}
    def cases(self,ids):
        """Test ids grouped by function: [(function, [case words])]"""
        out=[]
        for t in ids:
            f,c=self.case[t]
            if not out or out[-1][0]!=f:out.append((f,[]))
            out[-1][1].append(c)
        return out
    def target(self,s):
        if s=='*':return 'all'
        if s[0].isdigit():return ', '.join(self.of[f]+' '+' '.join(cs) for f,cs in self.cases(s.split(',')))
        return ' '.join(self.of[k] for k in s)
    def untarget(self,s):
        if s=='all':return '*'
        if all(x in self.id for x in s.split(' ')):return ''.join(self.id[x] for x in s.split(' '))
        ids=[]
        for part in s.split(', '):
            f,*cs=part.split(' ')
            if not cs:raise ValueError('function without a case')
            ids+=[self.caseid[self.id[f],c] for c in cs]
        return ','.join(ids)
def words(row,nm,read=False):
    """What the writer writes. With read=True the program adds what the diff already proves."""
    k,r,s,why,n=row;head=WORDS[k]
    if k=='done':body=nm.of[nm.ix.changed[r]] if read else ''
    elif k=='test':
        gs=nm.ix.testrows(s)
        if not any(fs for _,fs in gs):body=('all' if s[0]=='*' else ' '.join(nm.of[f] for f,_ in gs))+' ok'
        else:
            assert s[0]!='*','full suites with failures travel as the log digest'
            body=', '.join(nm.of[f]+(' fail '+' '.join(nm.case[t][1] for t in fs) if fs else ' ok') for f,fs in gs)
    elif k=='finding':body=' '.join(nm.of[f] for f,_ in nm.ix.findings(s))
    elif k=='handoff':body='patch' if not s else 'log' if s=='*' else nm.target(s)
    else:body=nm.target(s)
    out=head+(' '+body if body else '')+(': '+why if why else '')
    return out+('. '+n if n else '')
def tidy(line):
    """Two habits of a real writer, brought to the one standard form. Nothing else is forgiven.
    `bug x: reason.` loses its closing period. `tested a ok, b ok` becomes `tested a b ok`."""
    verb=line.partition(' ')[0]
    if KIND.get(verb) in WHY and '. ' not in line and ': ' in line and line.endswith('.') and not line.endswith('..'):line=line[:-1]
    if verb=='tested':
        parts=line[len('tested '):].split(', ')
        if len(parts)>1 and all(re.fullmatch(r'\w+ ok',p) for p in parts):line='tested '+' '.join(p[:-3] for p in parts)+' ok'
    return line
def unwords(rev,line,nm):
    """Line and stamp back to the full event. Accepts the written and the read shape, after tidy."""
    line=tidy(line)
    ix=nm.ix;h,_,n=line.partition('. ')
    head,colon,why=h.partition(': ')
    verb,_,body=head.partition(' ')
    k=KIND[verb];s=''
    if k=='done':pass
    elif k=='test':
        if body=='all ok':s='*0'
        elif body.endswith(' ok') and ',' not in body and 'fail' not in body.split(' '):s=nm.untarget(body[:-3])+'0'
        else:
            fs=bits=''
            for part in body.split(', '):
                f,state,*cs=part.split(' ');fs+=nm.id[f]
                if (state=='fail')!=bool(cs) or state not in ('ok','fail'):raise ValueError('state')
                bits+=str(sum(1<<ix.ids(nm.id[f]).index(nm.caseid[nm.id[f],c]) for c in cs))
            s=fs+bits
    elif k=='finding':s=''.join(nm.id[f]+str(ix.line[nm.id[f]]) for f in body.split(' '))
    elif k=='handoff':s={'patch':'','log':'*'}.get(body) if body in ('patch','log') else nm.untarget(body)
    else:s=nm.untarget(body)
    row=(k,rev,s,why,n)
    if bool(why)!=(k in WHY) or rev not in ix.rev or (k=='done' and rev not in ix.changed):raise ValueError('field')
    if line not in (words(row,nm),words(row,nm,True)):raise ValueError('not canonical')
    return row
def signs(row,nm,g):
    k,r,s,why,n=row
    if k=='test':
        gs=nm.ix.testrows(s)
        body='*' if s[0]=='*' else ','.join(nm.of[f]+''.join(' '+nm.case[t][1] for t in fs) for f,fs in gs)
    elif k=='finding':body=','.join(nm.of[f] for f,_ in nm.ix.findings(s))
    elif k in('done','handoff') and not s:body=''
    elif s=='*':body='*'
    elif s[0].isdigit():body=','.join(nm.of[f]+' '+' '.join(cs) for f,cs in nm.cases(s.split(',')))
    else:body=','.join(nm.of[x] for x in s)
    return g[k]+body+(':'+why if why else '')+('|'+n if n else '')
def unsigns(rev,line,nm,g):
    ix=nm.ix;k={v:a for a,v in g.items()}[line[0]]
    h,bar,n=line[1:].partition('|');body,_,why=h.partition(':')
    parts=[p.split(' ') for p in body.split(',')] if body and body!='*' else []
    if k=='test':
        s='*0' if body=='*' else ''.join(nm.id[p[0]] for p in parts)
        if body!='*':
            bits=''.join(str(sum(1<<ix.ids(nm.id[p[0]]).index(nm.caseid[nm.id[p[0]],c]) for c in p[1:])) for p in parts)
            s+=bits if int(bits) else '0'
    elif k=='finding':s=''.join(nm.id[p[0]]+str(ix.line[nm.id[p[0]]]) for p in parts)
    elif body in('','*'):s=body
    elif len(parts[0])>1:s=','.join(nm.caseid[nm.id[p[0]],c] for p in parts for c in p[1:])
    else:s=''.join(nm.id[p[0]] for p in parts)
    row=(k,rev,s,why,n)
    if bool(why)!=(k in WHY) or rev not in ix.rev or (k=='done' and rev not in ix.changed) or signs(row,nm,g)!=line:raise ValueError('not canonical')
    return row
# ---- short reads -------------------------------------------------------------------------------
ROWRE=re.compile(r'^(test_\w+) \(.*?\) \.\.\. (ok|FAIL)$',re.M)
def digest(log,nm):
    """A test log as its result. Failed cases by function with their own assertion, passes as a count."""
    res=dict(ROWRE.findall(log));m=re.search(r'Ran (\d+) tests? in ([\d.]+s)\n\n(OK|FAILED.*)\n',log)
    assert m and len(res)==int(m[1])==30
    bad={t for t,v in res.items() if v=='FAIL'}
    out=[f'{m[1]} run, {30-len(bad)} ok, {len(bad)} failed, {m[2]}']
    if not bad:out=[f'{m[1]} run, all ok, {m[2]}']
    blocks=dict(re.findall(r'^FAIL: (test_\w+) .*?\n-+\n(.*?)(?=\n=====|\n-----)',log,re.M|re.S))
    assert set(blocks)==bad
    for i,f in enumerate(LET):
        for t in nm.ix.ids(f):
            if nm.ix.rows[t] in bad:
                said=re.search(r'^AssertionError: (.*)$',blocks[nm.ix.rows[t]],re.M)[1]
                out.append(f'{nm.of[f]} {nm.case[t][1]}: {said}')
    return '\n'.join(out)
def relog(short,nm):
    """Byte-exact original of a passing log. A failing log keeps its traces on disk and is not rebuilt."""
    m=re.fullmatch(r'30 run, all ok, ([\d.]+s)',short)
    if not m:raise ValueError('traces stay in the file')
    rows=''.join(f'{t} (test_rill.TestRill.{t}) ... ok\n' for t in sorted(nm.ix.test.values()))
    return rows+'\n'+'-'*70+f'\nRan 30 tests in {m[1]}\n\nOK\n'
def change(root,rev,nm):
    """The changed function, old line and new line. States whether callers must look again."""
    ix=nm.ix;h=ix.history[list(ix.rev).index(rev)];f=ix.changed[rev];path=ix.file[ix.fn[f][0]]
    old,new=[git(root,'show',x+':'+path).split('\n') for x in (h+'~1',h)]
    d=[x for x in difflib.ndiff(old,new) if x[0] in '+-']
    return '\n'.join([next(x for x in new if x.startswith('def '+nm.of[f]+'('))]+[x[0]+x[2:] for x in d])
def repatch(short,root,rev,nm):
    """Apply the short change to the parent commit and let Git write the original patch again."""
    ix=nm.ix;i=list(ix.rev).index(rev);h=ix.history[i];f=ix.changed[rev];path=ix.file[ix.fn[f][0]]
    head,*ops=short.split('\n');old=git(root,'show',h+'~1:'+path).split('\n')
    minus=[x[1:] for x in ops if x[0]=='-'];plus=[x[1:] for x in ops if x[0]=='+']
    at=old.index(minus[0],old.index(head));assert old[at:at+len(minus)]==minus
    new=old[:at]+plus+old[at+len(minus):]
    assert new==git(root,'show',h+':'+path).split('\n')
    return subprocess.check_output(['git','-c','core.autocrlf=false','diff','--no-color','--unified=1',h+'~1',h],cwd=root).decode('utf8')
def signature(src):return '\n'.join(re.findall(r'^\s*(?:def|class) .*$',src,re.M))
