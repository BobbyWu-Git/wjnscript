"""Create a standalone, deterministic, entirely invented fixture. Never modify an existing checkout."""
import os,subprocess,sys,unittest,io,json,ast,hashlib
from pathlib import Path
BASE=Path(__file__).resolve().parent
ROOT=BASE/'scratch'/'r34fixture'
D=BASE/'round16'
REV='PQRSTUVWXYZ'
FN='ABCDEFGHIJ'
# Ingestion for a battery monitor. Each function has three real regression cases.
CASES=[
('clean','clean_label','v.strip(" ")','v.strip()', [('spaces',' a ','a'),('tab','\tx\t','x'),('newline','b\n','b')]),
('clean','split_tag','v.split("=")','v.split("=",1)',[('simple','a=b',['a','b']),('nested','k=a=b',['k','a=b']),('empty','z=',['z',''])]),
('clock','minute_slot','int(v/60)','v//60',[('positive',75,1),('negative',-1,-1),('prior',-61,-2)]),
('clock','wrap_hour','abs(v)%24','v%24',[('day',25,1),('before',-1,23),('midnight',0,0)]),
('levels','fill_level','v or 50','50 if v is None else v',[('default',None,50),('zero',0,0),('positive',9,9)]),
('levels','valid_level','isinstance(v,int) and v<=100','type(v) is int and 0<=v<=100',[('edge',100,True),('negative',-1,False),('boolean',True,False)]),
('report','recent_pair','v[-1:]','v[-2:]',[('single',[4],[4]),('long',[1,2,3],[2,3]),('pair',[5,6],[5,6])]),
('report','unique_labels','sorted(set(v))','list(dict.fromkeys(v))',[('empty',[],[]),('order',['z','a'],['z','a']),('dupe',['b','a','b'],['b','a'])]),
('series','all_pairs','list(zip(v[::2],v[1::2]))','list(zip(v,v[1:]))',[('short',[4,2],[(4,2)]),('odd',[1,2,3],[(1,2),(2,3)]),('even',[1,2,3,4],[(1,2),(2,3),(3,4)])]),
('series','count_pages','v//8+1','(v+7)//8',[('partial',7,1),('exact',16,2),('zero',0,0)])]
def git(*args,root=ROOT,stamp=None):
    env=os.environ.copy()
    if stamp!=None:
        for who in ('AUTHOR','COMMITTER'):
            env.update({f'GIT_{who}_NAME':'Rill Fixture',f'GIT_{who}_EMAIL':'demo@example.invalid',f'GIT_{who}_DATE':f'2025-03-01T09:{stamp:02}:00+0000'})
    return subprocess.check_output(['git','-c','core.autocrlf=false','-c','commit.gpgsign=false',*args],cwd=root,env=env).decode('utf8').replace('\r\n','\n')
def save(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=1)+'\n').encode())
def files(n):
    out={'test_rill.py':'import unittest\n\n'}
    for i,(file,name,old,new,tests) in enumerate(CASES):
        path='rill/'+file+'.py'
        out[path]=out.get(path,'')+f'def {name}(v):\n    return {new if i<n else old}\n\n\n'
        out['test_rill.py']+=f'from rill.{file} import {name}\n'
    out['test_rill.py']+='\n\nclass TestRill(unittest.TestCase):\n'
    for _,name,_,_,tests in CASES:
        for case,x,y in tests:
            out['test_rill.py']+=f'    def test_{name}_{case}(self):\n        self.assertEqual({name}({x!r}), {y!r})\n\n'
    return {k:v.rstrip()+'\n' for k,v in out.items()}
def run_tests():
    # Run only the invented tests, once at each revision. No shell or downloaded packages.
    cmd=[sys.executable,'-B','-m','unittest','-v','test_rill']
    proc=subprocess.run(cmd,capture_output=True,cwd=ROOT)
    out=proc.stderr.decode('utf8').replace('\r\n','\n').replace(str(ROOT),'fixture')
    assert proc.returncode in (0,1) and 'Ran 30 tests' in out and 'ERROR' not in out
    return out
def make():
    ROOT.mkdir(exist_ok=False)
    git('init','-q','--initial-branch=fixture')
    (ROOT/'rill').mkdir()
    receipt=[]
    for i,r in enumerate(REV):
        fs=files(i)
        for k,v in fs.items():
            (ROOT/k).write_bytes(v.encode())
        git('add','--',*fs)
        git('commit','-q','-m','Baseline monitor' if not i else 'Fix '+CASES[i-1][1],stamp=i)
        log=run_tests()
        (D/'logs'/f'{r}.txt').write_bytes(log.encode())
        h=git('rev-parse','HEAD').strip()
        failures=sum(' ... FAIL' in x for x in log.splitlines())
        assert 0<=failures<=30
        receipt.append(dict(id=r,commit=h,tests=30,passed=30-failures,failed=failures))
        if i:
            patch=git('diff','--no-color','--unified=1','HEAD~1','HEAD')
            (D/'diffs'/f'{r}.patch').write_bytes(patch.encode())
    assert all(y['failed']<x['failed'] for x,y in zip(receipt,receipt[1:])) and receipt[-1]['passed']==30
    assert not git('status','--porcelain') and not git('remote')
    save(D/'history.json',receipt)
    print([(r['id'],r['passed']) for r in receipt])
if __name__=='__main__':
    for k in ('diffs','logs'):(D/k).mkdir(exist_ok=True)
    make()
