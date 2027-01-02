"""Rill demo for WJNscript. The runtime reads a Git snapshot, an event book and one line only."""
from pathlib import Path
import re,ast,subprocess,json,sys
from itertools import groupby
LET='ABCDEFGHIJ';REVS='PQRSTUVWXYZ'
def join(items):return ', '.join(items)
def git(root,*args):
    return subprocess.check_output(['git',*args],cwd=root).decode('utf8').strip()
class Index:
    def __init__(self,root,tip):
        # The immutable anchor fixes the name space. New commits append. No sorting by changed contents.
        self.history=git(root,'rev-list','--first-parent','--reverse',tip).splitlines()
        if not 1<=len(self.history)<=11:raise ValueError('unsupported fixture history')
        self.rev={k:x[:8] for k,x in zip(REVS,self.history)}
        if len(set(self.rev.values()))!=len(self.rev):raise ValueError('ambiguous revision')
        base=self.history[0]
        paths=git(root,'ls-tree','--name-only','-r',base).splitlines()
        self.file=dict(zip('abcdef',paths,strict=True))
        self.fn={};self.test={};self.changed={};self.line={}
        for label,path in self.file.items():
            tree=ast.parse(git(root,'show',base+':'+path))
            for node in tree.body:
                if isinstance(node,ast.FunctionDef):
                    key=LET[len(self.fn)];self.fn[key]=(label,node.name)
                    self.line[key]=node.body[0].lineno
                if isinstance(node,ast.ClassDef):
                    for x in node.body:
                        if isinstance(x,ast.FunctionDef) and x.name.startswith('test_'):
                            self.test[f'{len(self.test)+1:02}']=x.name
        assert len(self.fn)==10 and len(self.test)==30
        for k,t in self.test.items():
            assert t.startswith('test_'+self.fn[LET[(int(k)-1)//3]][1]+'_')
        # Read small Python blobs in one Git process. Never run a repository file to build names.
        queries=[h+':'+p for h in self.history for p in paths]
        raw=subprocess.check_output(['git','cat-file','--batch'],cwd=root,input=('\n'.join(queries)+'\n').encode())
        blobs={};start=0
        for q in queries:
            end=raw.index(b'\n',start)
            meta=raw[start:end].split()
            if len(meta)!=3 or meta[1]!=b'blob':raise ValueError('snapshot changed')
            size=int(meta[2])
            blobs[q]=raw[end+1:end+1+size]
            start=end+2+size
        for i,(key,sha) in enumerate(list(self.rev.items())[1:],1):
            h0,h1=self.history[i-1:i+1]
            delta_paths=[p for p in paths if blobs[h0+':'+p]!=blobs[h1+':'+p]]
            if len(delta_paths)!=1 or delta_paths[0]==self.file['f']:raise ValueError('unsupported snapshot change')
            path=delta_paths[0]
            before,after=[ast.parse(blobs[h+':'+path]) for h in (h0,h1)]
            assert [f.name for f in before.body]==[f.name for f in after.body]
            delta=[x.name for x,y in zip(before.body,after.body) if ast.dump(x)!=ast.dump(y)]
            changed=[k for k,(tag,f) in self.fn.items() if self.file[tag]==path and f in delta]
            assert len(changed)==1
            self.changed[key]=changed[0]
            assert all(self.line[k]==n.body[0].lineno for n in after.body for k,(tag,f) in self.fn.items() if f==n.name)
        self.rows={**self.rev,**self.file,**{k:v[1] for k,v in self.fn.items()},**self.test}
    def ids(self,k):
        return [f'{i:02}' for i in range(1,31) if (i-1)//3==LET.index(k)]
    def scopes(self,s):
        if s=='*':return ['*']
        if re.fullmatch('[A-J]+|[a-e]+',s):ret=list(s)
        elif re.fullmatch(r'\d\d(?:,\d\d)*',s):ret=s.split(',')
        else:raise ValueError('unknown target')
        if len(set(ret))!=len(ret) or not all(k in self.rows for k in ret):raise ValueError('unknown or repeated target')
        return ret
    def scope(self,s):
        a=self.scopes(s)
        if s=='*':return 'the entire suite'
        return ', '.join(self.rows[k] for k in a)
    def testrows(self,s):
        m=re.fullmatch(r'([A-J]+|\*)([0-7]+)',s)
        if not m:raise ValueError('missing results')
        labels=LET if m[1]=='*' else m[1]
        if len(set(labels))!=len(labels):raise ValueError('duplicate test group')
        bits=m[2]
        if bits=='0':bits='0'*len(labels)
        if len(labels)!=len(bits) or (int(bits)==0 and m[2]!='0'):raise ValueError('bad mask count')
        return [(k,[t for j,t in enumerate(self.ids(k)) if int(b)&(1<<j)]) for k,b in zip(labels,bits)]
    def findings(self,s):
        items=re.findall(r'([A-J])([1-9]\d*)',s)
        if not items or ''.join(k+n for k,n in items)!=s or any(int(n)!=self.line[k] for k,n in items):raise ValueError('invalid line reference')
        return items
def unpack(w,signs,ix):
    kind={v:k for k,v in signs.items()}[w[0]]
    h,bar,notice=w[1:].partition('|')
    key,space,reason=h.partition(' ')
    rev=key[0];s=key[1:]
    if rev not in ix.rev or bool(reason)!=(kind in ('reason','finding','blocked','ruling')):raise ValueError('invalid kind or reason')
    if kind=='done' or (kind=='handoff' and not s):
        if s or rev not in ix.changed:raise ValueError('missing diff')
    elif kind=='test':ix.testrows(s)
    elif kind=='finding':ix.findings(s)
    else:ix.scopes(s)
    if (bar and not notice) or (space and not reason):raise ValueError('empty field')
    return kind,rev,s,reason,notice
def signal(kind,rev,s,reason,notice,signs):
    return signs[kind]+rev+s+(' '+reason if reason else '')+('|' +notice if notice else '')
def tell(row,ix):
    k,r,s,why,n=row;v=ix.rev[r]
    if k=='order':
        obj=ix.scope(s)
        a=f'Run {obj} at {v}.' if s=='*' or s[0].isdigit() else f'Run the tests for {obj} at {v}.'
    elif k=='question':a=f'Does {ix.scope(s)} pass at {v}?'
    elif k=='done':
        f=ix.changed[r];a=f'I fixed {ix.rows[f]} in {ix.file[ix.fn[f][0]]} in commit {v}.'
    elif k=='blocked':a=f'Work on {ix.scope(s)} at {v} is blocked because {why}.'
    elif k=='reason':a=f'I changed {ix.scope(s)} in {v} because {why}.'
    elif k=='ruling':a=f'I reject the current behavior of {ix.scope(s)} at {v} because {why}.'
    elif k=='handoff':a=f'Please take over the review of '+('the complete test log at '+v if s=='*' else ix.scope(s)+' at '+v if s else 'the full patch for '+v)+'.'
    elif k=='finding':
        obj=join(f'{ix.rows[t]} in {ix.file[ix.fn[t][0]]} at line {line}' for t,line in ix.findings(s))
        a=f'I found a defect at {v} in {obj}. '+why[0].upper()+why[1:]+'.'
    elif k=='test':
        groups=ix.testrows(s)
        fails=[ix.rows[t] for _,fs in groups for t in fs]
        obj='the entire suite' if s.startswith('*') else 'the tests for '+join(ix.rows[t] for t,_ in groups)
        a=f'At {v} I ran {obj}. '+('Only '+join(fails)+' failed.' if fails else 'All passed.')
    else:raise ValueError('unknown event')
    return a+(' '+n if n else '')
def encode(text,signs,ix):
    """Parse controlled sentences without the sender's input, answer key or prior messages."""
    inverse={v:k for k,v in ix.rows.items()}
    def ids(scope):
        if scope=='the entire suite':return '*'
        tags=[inverse[x] for x in scope.split(', ')]
        return (',' if tags[0].isdigit() else '').join(tags)
    sha=r'([0-9a-f]{8})'
    tests=[
    ('order',r'Run (?:the tests for )?(.+?) at '+sha+r'\.'),
    ('question',r'Does (.+?) pass at '+sha+r'\?'),
    ('done',r'I fixed .+? in commit '+sha+r'\.'),
    ('blocked',r'Work on (.+?) at '+sha+r' is blocked because (.+?)\.'),
    ('reason',r'I changed (.+?) in '+sha+r' because (.+?)\.'),
    ('ruling',r'I reject the current behavior of (.+?) at '+sha+r' because (.+?)\.'),
    ('handoff',r'Please take over the review of (?:the full patch for |(.+?) at )'+sha+r'\.'),
    ('finding',r'I found a defect at '+sha+r' in (.+?)\. (.+?)\.'),
    ('test',r'At '+sha+r' I ran (?:the tests for )?(.+?)\. (All passed|Only .+? failed)\.')]
    for k,p in tests:
        m=re.fullmatch(p+r'(?: (.+))?',text)
        if not m:continue
        *a,n=m.groups();s=why=''
        if k=='done':r=inverse[a[0]]
        elif k=='finding':
            r=inverse[a[0]]
            s=''.join(inverse[part.split(' in ')[0]]+part.split(' at line ')[1] for part in a[1].split(', '))
            why=a[2][0].lower()+a[2][1:]
        elif k=='test':
            r=inverse[a[0]];s=ids(a[1]);fs=set() if a[2]=='All passed' else {inverse[v] for v in a[2][5:-7].split(', ')}
            s+=(''.join(str(sum(1<<j for j,t in enumerate(ix.ids(key)) if t in fs)) for key in (LET if s=='*' else s)) if fs else '0')
        else:
            r=inverse[a[1]];s=('*' if a[0]=='the complete test log' else ids(a[0])) if a[0] else ''
            if len(a)>2:why=a[2]
        w=signal(k,r,s,why,n or '',signs)
        if tell(unpack(w,signs,ix),ix)!=text:raise ValueError('not canonical')
        return w
    raise ValueError('not a controlled sentence')
if __name__=='__main__':
    root,op,msg=sys.argv[1:4];book=json.loads((Path(__file__).parent/'round16'/'book.json').read_bytes())
    ix=Index(root,book['anchor'])
    if op=='read':print(tell(unpack(msg,book['signs'],ix),ix))
    elif op=='write':print(encode(msg,book['signs'],ix))
    else:raise ValueError('use read or write')
