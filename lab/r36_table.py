"""Round 36: score and table from the saved replies, all four counters. Reads files only."""
import json,re,statistics as st
from r36_test import *
from r35_test_score import mentions
from r35_test_data import P
from r35_codec import unwords,words
NAMES4=('o200k','cl100k','Qwen','DeepSeek');OLD=T.D/'runs'
KEY=dict(order='測|试|試|run|test',question='[？?]|否|乎',done='修|fix',blocked='不可續|無以續|阻|礙|不能|未能|止|滯|无法|無法|不得|難',reason='改|易|因|故',handoff='審|閱|查|覽|review',ruling='不可|不允|不取|拒|不當|不受|不許|不納|駁|不合|未可|不宜|不准|非可|弗',finding='',test='過|通|敗|pass|fail')
def check(i,line,help):
    k,rev,s,why,n=deck[i-1];bad=[];body=line[:-len(n)] if n and line.endswith(n) else line
    if n and not line.endswith(n):bad.append('word-for-word text')
    fn,files,cs=mentions(re.sub(r'[^\x00-\x7f]',' ',body))
    if (ix.rev[rev] in line)==help:bad.append('commit')
    if not re.search(KEY[k],body):bad.append('kind')
    fnames=lambda ids:{nm.of[x] for x in ids}
    if k=='test':
        gs=ix.testrows(s);want={(nm.of[f],nm.case[t][1]) for f,fs in gs for t in fs}
        if cs!=want or (s[0]!='*' and fnames(f for f,_ in gs)-fn) or (s[0]=='*' and not re.search('全|皆|悉|盡|all',body)):bad.append('tests')
    elif s=='*':
        if not re.search('全|悉|盡|all|日誌',body):bad.append('target')
    elif s and s[0].isdigit():
        if cs!={(nm.of[nm.case[t][0]],nm.case[t][1]) for t in s.split(',')}:bad.append('cases')
    elif s and s[0].islower():
        if files!=fnames(s):bad.append('files')
    elif s or k=='done':
        if fn!=(fnames([ix.changed[rev]]) if k=='done' else fnames(f for f,_ in ix.findings(s)) if k=='finding' else fnames(s)):bad.append('function')
    elif not re.search('補丁|patch|變更|改動|差異',body):bad.append('patch')
    return bad
def rec(name,d=R):return json.loads((d/(name+'.json')).read_bytes())
def raw35(name):
    p=OLD/(name+'.json');p=p if p.exists() else OLD/(name+'.failed');return json.JSONDecoder().raw_decode(p.read_text(encoding='utf8'))[0]
sub=lambda a,b:[x-y for x,y in zip(a,b)];add=lambda *v:[sum(x) for x in zip(*v)]
mean=lambda v:[round(st.mean(x),1) for x in zip(*v)]
def main():
    wf=counts(write_prompt('mega',rule='')) ;blank={i:'' for i in range(1,61)};out={};base=set()
    rf=sub(counts(read_prompt('',{p['number']:p['normal'] for p in P})),counts('\n'.join(f"{p['number']}. {p['normal']}" for p in P)))
    flags=[];byline={}
    def arm(name,writes,rule,reads,wrong):
        w=mean([counts(x) for x in writes]);r=sub(counts(write_prompt('mega',rule=rule)),wf);e=mean([sub(counts(x),rf) for x in reads])
        out[name]=dict(wrote=w,rule=r,read=e,total=[round(x,1) for x in add(w,r,e)],right=sum(60-x for x in wrong),asked=60*len(wrong),runs=[len(writes),len(wrong)])
    for f,k in T.FORMS.items():
        rs=[raw35(f'write-{f}-{i}')['answer'][-1] for i in '123' if (OLD/f'write-{f}-{i}.json').exists() or (OLD/f'write-{f}-{i}.failed').exists()]
        sc=json.loads((T.D/'score.json').read_bytes())
        arm(f,rs,T.WRITE[f],[read_prompt(T.READ[f],{p['number']:p[k] for p in P})],[len(x['wrong']) for x in sc if x['form']==f and x['side']=='read'])
    for a in WRITE:
        ans=[answer(f'write-{a}-{i}') for i in '123' if (R/f'write-{a}-{i}.json').exists()];L=[lines(x) for x in ans]
        reads=[read_prompt(READ[a],x) for x in L];wrong=[grade(f'read-{a}-{i}',60) for i in '123' if (R/f'read-{a}-{i}.json').exists()]
        arm(a,ans,WRITE[a],reads,[len(x) for x in wrong]);out[a]['wrong']=wrong;byline[a]=L
        for i,x in enumerate(L,1):
            for n in range(1,61):
                b=check(n,x[n],a=='megahelp')
                if b:flags.append((a,i,n,b,x[n]))
        rc=[]
        for i,x in enumerate(L,1):
            w,r=rec(f'write-{a}-{i}')['usage'],rec(f'read-{a}-{i}')['usage']
            # Receipts: what the service billed. Input minus our own count must always leave the same fixed start.
            start=(w['input_tokens']-counts(write_prompt(a))[0],r['input_tokens']-counts(reads[i-1])[0]);base.update(start)
            assert rec(f'write-{a}-{i}')['ran_as']==[('gpt-6.3-astra','medium','None')] or rec(f'write-{a}-{i}')['ran_as']==[['gpt-6.3-astra','medium','None']]
            rc.append(dict(wrote=w['output_tokens']-w['reasoning_output_tokens'],thinking=w['reasoning_output_tokens']+r['reasoning_output_tokens'],whole=sum(u['input_tokens']+u['output_tokens'] for u in (w,r)),start=start))
        out[a]['receipts']=rc
    out['ours_now']=None;S=json.loads((T.D/'table.json').read_bytes())
    for k in S:out[k]['receipt_total']=round(S[k]['form'],1);out[k]['whole']=round(S[k]['whole'],1)
    for a in WRITE:
        q=out[a];w=st.mean(x['wrote'] for x in q['receipts']);q['receipt_total']=round(w+q['rule'][0]+q['read'][0],1);q['whole_today']=round(st.mean(x['whole'] for x in q['receipts']),1);q['whole']=round(q['whole_today']-2*(18876-18415),1)  # the client start grew by 461 since round 35
    if (R/'write-skill-1.json').exists():
        x=lines(answer('write-skill-1'));out['skill_check']=dict(wrote=counts(answer('write-skill-1')),found=len(x),flags=[(n,check(n,x[n],False)) for n in x if check(n,x[n],False)])
    from r36_count import mega
    M=[mega(i,x,True) for i,x in enumerate(deck,1)];hand=dict(enumerate(M,1))
    arm('megahelp_tightest_by_hand',['\n'.join(f'{i}. {x}' for i,x in hand.items())],WRITE['megahelp'],[read_prompt(NAMES,hand)],[])
    for k in out:
        if out[k] and 'rule' in out[k]:
            q=out[k];q['credits']=round((q['wrote'][0]*1000+(q['rule'][0]+q['read'][0])*200)/1e6,3)
    del out['ours_now'];o=out['wjn']
    for k,v in out.items():print(k,json.dumps(v,ensure_ascii=False))
    print('fixed starts seen',base)
    for a in (*WRITE,'megahelp_tightest_by_hand','ultra','helped'):print(a,'ours saves',[f'{100*(1-x/y):.1f}%' for x,y in zip(o['total'],out[a]['total'])],'receipts',f"{100*(1-o['receipt_total']/out[a]['receipt_total']):.1f}%" if 'receipt_total' in out[a] else '')
    print('flags');[print(*f) for f in flags]
    wins=[]
    for n in range(1,61):
        w=counts(P[n-1]['seen']);m=mean([counts(x[n]) for x in byline['megahelp']])
        if m[0]<w[0]:wins.append([n,deck[n-1][0],w[0],m[0],byline['megahelp'][0][n],P[n-1]['seen']])
    print('megahelp shorter than ours on',len(wins));[print(*w,sep=' | ') for w in wins]
    (D/'table.json').write_bytes((json.dumps(dict(counters=NAMES4,arms=out,flags=flags,megahelp_shorter=wins),ensure_ascii=False,indent=1)+'\n').encode())
if __name__=='__main__':main()
