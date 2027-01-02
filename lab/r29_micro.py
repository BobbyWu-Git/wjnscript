"""Programmatic single removals. A lower count is not sufficient for acceptance."""
from r29_platform import *
from r27_summary import full
from counters import counts
import unicodedata,itertools
from collections import Counter
from guard11 import wait_room
def price(s):return list(ct(s))
def delete_probes(stage,name):
    wait_room()
    cell=next(x for x in get_arms(stage) if x['id']==name)
    p=D/stage/'micro';doc,_,groups=full(stage)
    book=guide(stage,cell)[0];original=price(book)
    booktests=[]
    for i,t in enumerate(book.splitlines(keepends=True)):
        ls=book.splitlines(keepends=True)
        less=price(''.join(ls[:i]+ls[i+1:]))
        booktests.append(dict(line=i+1,before=original,after=less,change=[x-y for x,y in zip(original,less)]))
    trials=Counter();page_results=[];examples=[]
    # Recount entire edited pages including the neighbors and all literal delivery.
    # Do not cache altered pages. Only a response with equal decoded content is interchangeable without a new trial.
    import gzip
    p.mkdir(parents=True,exist_ok=True)
    with gzip.open(p/'all-deletions.jsonl.gz','wt',encoding='utf8') as out:
        for i,j in enumerate(packets12(stage)):
            q=pathof(stage,cell,i)
            if not (q/'writer.json').exists():continue
            tx=get(q/'writer.json')
            if 'error' in tx:continue
            text=text_of(tx)
            wire=deliver(j,text,cell)
            if not wire:continue
            page='\n'.join(wire)
            size=[x+y for x,y in zip(ct(text),ct(page))]
            trials['pages']+=1
            for k,ch in enumerate(text):
                if k%256==0:wait_room()
                kind='newline' if ch=='\n' else 'space' if ch.isspace() else 'digit' if ch.isdigit() else 'punctuation' if unicodedata.category(ch)[0] in 'PS' else 'script' if not ch.isascii() else 'letter'
                trials['tested']+=1;trials[kind]+=1
                shorter=text[:k]+text[k+1:]
                cost0=counts(shorter)
                target=deliver(j,shorter,cell)
                if target is None:
                    # Broken framing must transmit all the original lines as a recovery.
                    trials['framing']+=1
                    target=[m['reference'] for m in j['items']]
                    state='framing'
                else:state='same delivery' if wire==target else 'different'
                cost1=counts('\n'.join(target))
                net=[a-b-c for a,b,c in zip(size,cost0,cost1)]
                if net[0]>0:trials['shorter_primary']+=1
                if min(net)>=0 and max(net)>0:
                    trials['shorter_no_regressions']+=1
                    if state=='same delivery':
                        trials['eligible']+=1
                        if len(examples)<10:examples.append([i,k,ch,net])
                out.write(json.dumps([i,k,kind,net,state])+'\n')
            # Recompute cumulative safe edits instead of summing isolated BPE deltas.
            result=text
            for k in reversed(range(len(text))):
                if text[k] not in '\n\t ':continue
                trial=result[:k]+result[k+1:]
                if deliver(j,trial,cell)!=wire:continue
                diff=[x-y for x,y in zip(ct(result),ct(trial))]
                if min(diff)>=0 and max(diff)>0:result=trial
            page_results.append(dict(page=i,old=ct(text),equivalent=ct(result),same=wire==deliver(j,result,cell)))
    # Price every character and every full declaration in the shared book independently.
    records=[]
    for k,x in enumerate(book):
        after=price(book[:k]+book[k+1:])
        records.append([k,[a-b for a,b in zip(original,after)]])
    z=dict(winner=name,across=trials,lines=booktests,book_chars=records,examples=examples,pages=page_results)
    write(p/'summary.json',z)
    print(trials,'book characters',len(book),'lines',len(booktests),'equivalent',sum(a['old'][0]-a['equivalent'][0] for a in page_results))
if __name__=='__main__':delete_probes(sys.argv[1],sys.argv[2])
