"""Round 37: count and grade from the saved replies. Reads files only."""
import json,re,statistics as st
from r37_test import *
NAMES4=('o200k','cl100k','Qwen','DeepSeek')
sub=lambda a,b:[x-y for x,y in zip(a,b)];add=lambda *v:[round(sum(x),1) for x in zip(*v)]
mean=lambda v:[round(st.mean(x),1) for x in zip(*v)]
def main(save=True):
    blank=counts(read_prompt({i:'' for i in range(1,21)}));wf=counts(write_prompt('mega',''));out={};L={};per={}
    for a in RULES:
        reps=[i for i in '12' if (R/f'read-{a}-{i}.json').exists()];ans=[answer(f'write-{a}-{i}') for i in reps];L[a]=[lines(x) for x in ans]
        wrote=mean([counts(x) for x in ans]);rule=sub(counts(write_prompt(a)),wf)
        # The numbers in front of the messages are in both texts, as in rounds 35 and 36.
        read=mean([counts('\n'.join(f'{i}. {x[i]}' for i in range(1,21))) for x in L[a]])
        bare=mean([[sum(c) for c in zip(*(counts(x[i]) for i in range(1,21)))] for x in L[a]])
        wrong=[grade(f'read-{a}-{i}') for i in reps]
        u=[[json.loads((R/f'{s}-{a}-{i}.json').read_bytes())['usage'] for s in('write','read')] for i in reps]
        out[a]=dict(passes=len(reps),wrote=wrote,rule=rule,read=read,total=add(wrote,rule,read),messages=bare,wrong=wrong,asked=40*len(reps),thinking=[sum(x['reasoning_output_tokens'] for x in p) for p in u],
            receipt_wrote=[p[0]['output_tokens'] for p in u],starts=[p[0]['input_tokens']-counts(write_prompt(a))[0] for p in u]+[p[1]['input_tokens']-counts(read_prompt(x))[0] for p,x in zip(u,L[a])],whole=round(st.mean(sum(x['input_tokens']+x['output_tokens'] for x in p) for p in u),1))
        per[a]=[mean([counts(x[i]) for x in L[a]]) for i in range(1,21)]
    bad=[]
    for p,x in enumerate(L['open'],1):
        for i in range(1,21):
            try:assert wjnopen.line(*wjnopen.parse(x[i]))==x[i]
            except ValueError as e:bad.append((p,i,str(e),x[i]))
    plain=[{i:x[i].partition(': ')[2] for i in x} for x in L['open']]
    out['open']['refused']=len(bad)
    out['open_without_first_word']=dict(messages=mean([[sum(c) for c in zip(*(counts(x[i]) for i in range(1,21)))] for x in plain]))
    o,m,u=out['open'],out['mega'],out['ultra']
    out['saved_percent']={k:{f:[round(100*(1-a/b),1) for a,b in zip(o[f],v[f])] for f in('total','messages')} for k,v in(('mega',m),('ultra',u))}
    rate=lambda v:sum(map(len,v['wrong']))/v['asked']
    out['pass']=dict(fewer_with_rules=o['total'][0]<m['total'][0],fewer_messages=o['messages'][0]<m['messages'][0],no_more_wrong=rate(o)<=rate(m),all_accepted=not bad)
    out['shorter']={k:dict(open=sum(a[0]<b[0] for a,b in zip(per['open'],per[k])),other=sum(a[0]>b[0] for a,b in zip(per['open'],per[k]))) for k in('mega','ultra')}
    for k,v in out.items():print(k,json.dumps(v))
    for b in bad:print('REFUSED',*b)
    for i in range(1,21):
        print('##',i,*(f'{a} {per[a][i-1][0]}' for a in RULES))
        for a in RULES:
            for x in L[a]:print('   ',a,x[i])
    if save:(D/'table.json').write_bytes((json.dumps(dict(counters=NAMES4,**out,per_message={a:[x[0] for x in v] for a,v in per.items()}),indent=1)+'\n').encode())
if __name__=='__main__':main()
