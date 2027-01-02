"""Same 40 practiced meanings. Recover grammatical role by permutation, by suffixes or by default-silent endings."""
from r18_search import *
import itertools
D19=root('r19')/'matched'
modes=('position','sound','silent','syllable')
rootacts={'点':('count','counted'),'查':('check','checked'),'画':('sketch','sketched'),'記':('record','recorded')}
objects={'箱':'boxes','件':'parts','板':'panels','本':'books'}
places={'西':'west room','东':'east room','南':'south room','北':'north room'}
marks=[(0,1),(3,5),(6,7,8),(9,10)]
selectors=list(itertools.product(*marks))
orders=[''.join(p) for p in itertools.permutations("RNOL")]
def readings(index,r,num,o,loc):
    who,when,form,source=selectors[index]
    subject='I' if who==0 else 'You'
    v,past=rootacts[r];q=objects[o]
    if form==6:phrase=subject+' '+(past if when==3 else 'will '+v)
    elif form==7:phrase=subject+' '+('did not ' if when==3 else 'will not ')+v
    else:phrase=('Did ' if when==3 else 'Will ')+('I' if who==0 else 'you')+' '+v
    phrase+=f' {num} {q} in the {places[loc]}'+('?' if form==8 else '.')
    evidence='The record is confirmed.' if source==9 else 'The record is unverified.'
    return phrase,evidence
def data19():
    rng=random.Random(91820)
    j=dict(prior='Invented studio exercise.',messages=[]);details=[]
    indices=list(range(24))+rng.sample(range(24),16)
    rng.shuffle(indices)
    for i,k in enumerate(indices):
        v=[rng.choice(list(rootacts)),str(rng.randint(2,28)),rng.choice(list(objects)),rng.choice(list(places))]
        phrase,notice=readings(k,*v)
        # Carry BOTH certainty levels literally in every arm.
        j['messages'].append(dict(text=phrase+' {{'+notice+'}}',num=i+1))
        details.append((k,dict(zip('RNOL',v))))
    return j,details
def choose():
    pool=get(P18/'proposals/pool.json')
    eligible={};origin={}
    for k in list(dict.fromkeys(itertools.chain(*marks))):
        hits=[]
        for lang,t in pool[f'M{k}'].items():
            s=t.strip('-')
            if not valid(s) or not s.isalpha() or len(s)>3 or s in eligible.values():continue
            whole=ct('画13件南'+s)
            if max(ct(s))>1:continue
            hits.append((max(whole),sum(whole),len(s),lang,s))
        if not hits:
            for lang,t in pool[f'M{k}'].items():
                s=t.strip('-')
                if valid(s) and s.isalpha() and s not in eligible.values():
                    c=ct('画13件南'+s);hits.append((max(c),sum(c),len(s),lang,s))
        z=min(hits);eligible[k]=z[-1];origin[k]=z[-2]
    return eligible,origin
def code19(mode,index,features):
    if mode=='position':return ''.join(features[t] for t in orders[index])
    affix,_=choose()
    if mode=='syllable':return ''.join(features.values())+list("あいうえおかきくけこさしすせそたちつてとなにぬね")[index]
    return ''.join(features.values())+''.join(affix[k] for j,k in enumerate(selectors[index]) if mode=='sound' or k!=marks[j][0])
def decode19(mode,line):
    result=[]
    seq=re.findall(r'\d+|[^\d]',line);affix,_=choose()
    for i,k in enumerate(selectors):
        order=orders[i] if mode=='position' else 'RNOL'
        vals=dict(zip(order,seq))
        if len(vals)!=4 or not vals['N'].isdigit():continue
        if any(vals[h] not in table for h,table in zip('ROL',[rootacts,objects,places])):continue
        vals={k:vals[k] for k in 'RNOL'}
        if line==code19(mode,i,vals):
            result.append(readings(i,*vals.values()))
    if len(result)!=1:raise ValueError(line)
    return result[0]
labels={0:'I',1:'you',3:'simple past',5:'future with will',6:'affirmative',7:'negative without contractions',8:'question',9:'confirmed',10:'unverified'}
def guide19(mode):
    a,_=choose()
    intro="""Fictional language exercise only. Do not use tools. R is action, N decimal number, O object, L room. Meaning in English is subject, verb, number, object, in the room. For example the form is I counted 31 panels in the north room. A question in the past starts Did I or Did you, a future question starts Will I or Will you. A negative uses did not or will not. Keep all quantities unchanged. Each record also includes a separate literal sentence about certainty. The program carries that final sentence verbatim to the listener, who must include it unchanged. Never infer permission from a sign.
R """+' '.join(s+' '+v+'/'+p for s,(v,p) in rootacts.items())+'\nO '+' '.join(s+' '+x for s,x in objects.items())+'\nL '+' '.join(s+' '+x for s,x in places.items())+'\n'
    if mode in ('position','syllable'):
        intro+=('Arrange the four values in the position order listed below. No suffix.' if mode=='position' else 'Order RNOL, then append the one kana syllable that combines all four grammatical features.')+'\n'
        for i,k in enumerate(selectors):
            y=orders[i] if mode=='position' else code19(mode,i,dict.fromkeys('RNOL',''))
            intro+=y+' '+', '.join(labels[t] for t in k)+'\n'
    else:
        intro+='Order RNOL, then append endings in this exact order. '+('Use all four endings.' if mode=='sound' else 'Default means no marker in that category. Omit every default.')+'\n'
        for group in marks:
            intro+=' / '.join(('default' if mode=='silent' and i==0 else a[t])+' '+labels[t] for i,t in enumerate(group))+'\n'
    return intro
def prepare19():
    j,data=data19();a,o=choose()
    print(a,o)
    for mode in modes:
        packets=[code19(mode,k,f) for k,f in data]
        for l,m in zip(packets,j['messages']):
            assert ' '.join(decode19(mode,l))==raw(m)
        print(mode,ct(guide19(mode)),ct('\n'.join(packets)))
        write(D19/mode/'design.json',dict(guide=guide19(mode),signals=packets))
    write(D19/'practice.json',j);write(D19/'endings.json',dict(signs=a,origin=o))
def trial19(mode,live=False):
    p=D19/mode;j,data=data19();ms=j['messages']
    pre=guide19(mode);f=get(p/'design.json');assert f['guide']==pre
    tx=ask(p/'sender.json',pre+"Encode these 40 records. No blanks inside a signal. Return one signal per line, no numbering or commentary, omit the separate certainty sentence itself. Keep its grammatical meaning.\n"+'\n'.join(map(raw,ms)),live)
    text=tx['answer'][-1];sent=parse(text,40);assert all(sent)
    wire=[(v+' '+literal(m)).rstrip() for v,m in zip(sent,ms)]
    rx=ask(p/'reader.json',pre+"Decode all 40 records into ordinary English. Return just one line per input, including the complete unchanged final certainty sentence. No commentary.\n"+'\n'.join(wire),live)
    read=recover(wire,rx['answer'][-1]);score=fair(list(zip(ms,wire,read)),p/'grades',live)
    archived(j,p,wire,rx,score,live)
    wrong=[i for i,(s,v) in enumerate(zip(sent,f['signals']),1) if s!=v]
    w=ct(text);r=ct('\n'.join(wire))
    v=dict(method=mode,book=ct(pre),write=w,read=r,total=[x+y for x,y in zip(w,r)],right=score['right'],wrong=wrong,bill=dict(client(tx)+client(rx)))
    if live:write(p/'score.json',v)
    else:assert get(p/'score.json')==json.loads(json.dumps(v))
    print(v,flush=True)
if __name__=="__main__":
    from guard11 import batch
    if 'freeze' in sys.argv:prepare19()
    else:
        validate(False);batch(trial19,[(m,'live' in sys.argv) for m in modes],2)
