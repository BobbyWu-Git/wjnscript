"""Single authorized diagnostic submission. No other arm can be started here."""
from r32_trial import *
from r32b_client import request
import run12
D=D32/'b'
def frozen():
    assert sha((D32/'freeze.json').read_bytes())=='a33fd1d5033b0e2a0da7dee839866aa243a27b2296373a7c9fddc45ac5ad5773'
    h=get(D32/'freeze.json')
    for name,digest in h['scripts'].items():assert sha(Path(name).read_bytes())==digest
    assert sha((D32/'inputs.json').read_bytes())==h['source']
    assert sha((D32/'manifest.json').read_bytes())==h['manifest']
    ms=get(D32/'inputs.json')
    for k in ARMS:
        assert sha(writer(k,ms))==h['prompt'][k]
        x,y=books()[k]
        assert sha(x+chr(92)+'n'+y)==get(D32/'manifest.json')['books'][k]['digest']
    return ms
def admit(tag):
    run12.BASE=D
    while True:
        run12.meter('r32b',tag,71)
        if run12.available()>5:return
        run12.wait_room()
def send(tag,out,q):
    return request(q,str(Path('scratch/round11blank').resolve()),D/out,lambda:admit(tag))
if __name__=='__main__':
    q=writer('mix',frozen())
    assert sha(q)==get(D32/'arms/mix/writer.json')['prompt']
    print('MATCH',sha(q),flush=True)
    result=send('mix writer once','arms/mix/writer.json',q)
    print(result.get('error','received'),result.get('words',[]),result.get('non_text',[]),len(result.get('answer',[''])[-1].splitlines()))
