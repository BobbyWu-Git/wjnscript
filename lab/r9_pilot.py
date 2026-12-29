from r9_run import *
from replay_round5 import credits
def difference(r):
    return {k:v-r["setup"]["usage"][k] for k,v in r["resume"]["usage"].items()}
def pilot():
    for arm in ["setup","fresh","resume"]:
        ins=out=cached=ok=0;cr=seconds=0
        for p in sorted((D/"pilot").glob("*.json")):
            i=int(p.stem)
            r=get(p);x=r[arm]
            u=difference(r) if arm=="resume" else x["usage"]
            assert all(n>=0 for n in u.values())
            cr+=credits("Sol",u)
            seconds+=x["seconds"]
            cached+=u["cached_input_tokens"];ins+=u["input_tokens"];out+=u["output_tokens"]
            ok+=x["answer"]==[localcheck(job("dev",i)["events"][int(arm!="setup")])]
        print(arm,ins,out,cached,ok,round(cr,5),round(seconds,2))
if __name__=="__main__":pilot()
