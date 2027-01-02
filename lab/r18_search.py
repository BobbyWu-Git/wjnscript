"""Screen all ordinary shared tokens inside packets, including the expanded vocabulary when cl100k is omitted."""
from r18_global import *
import os,unicodedata as ud,hashlib,csv,io
os.environ['RAYON_NUM_THREADS']='1'
os.environ['TOKENIZERS_PARALLELISM']='false'
from counters import SOURCES,counter
import tiktoken
from tokenizers import Tokenizer
from guard11 import wait_room
Q=P18/'search'
def script(w):
    alphabetic={ud.name(x,'?').split()[0] for x in w if x.isalpha()}
    if not alphabetic:return 'digits' if w.strip().isdigit() else 'symbols'
    return '+'.join(sorted(alphabetic))
def generate():
    wait_room()
    allsets=[]
    for n in NAMES[:2]:
        enc=tiktoken.get_encoding(n)
        forms=set()
        for x in enc._mergeable_ranks:
            try:s=x.decode()
            except UnicodeDecodeError:continue
            if len(enc.encode_ordinary(s))==1:forms.add(s)
        allsets.append(forms)
    for n in NAMES[2:]:
        counter(n)
        t=Tokenizer.from_file(str(Path('scratch/counters')/(n+'.json')))
        data=t.decode_batch([[i] for i in range(t.get_vocab_size())])
        allsets.append({w for w in data if w and '�' not in w and len(t.encode(w,add_special_tokens=False).ids)==1})
    four=set.intersection(*allsets);three=allsets[0]&allsets[2]&allsets[3]
    complete=vocab()
    print("strict",len(four),"verified",len(complete),"expanded",len(three))
    # Use exact tokenization, even when a form does not survive Unicode normalization on every maker.
    three|=complete
    stable=[s for s in sorted(three) if s.isprintable() and s.strip()==s and '�' not in s]
    data=Counter(script(x) for x in three)
    namecounts=[]
    for aset in allsets+[complete,three,set(stable)]:
        namecounts.append(Counter(script(w) for w in aset if w.strip()))
    write(Q/'scripts.json',namecounts)
    write(Q/'inventory.json',dict(total=len(three),stable=len(stable),shared=len(complete),visible=sum(s.isprintable() and s.strip()==s for s in complete),onechar=sum(len(s)==1 for s in stable)))
    # Local recomputation of each pack-context score, reused where different concepts share the same two neighbors.
    return sorted(three)
def environments():
    # All four positions plus the ending, at the boundary of an actual short packet.
    # Each slot uses the identical neighbor profile for all possible meanings in the slot.
    return dict(S=('',"改3+a"),T=('修','3+a'),F=('修改3','a'),A=('修改3+',''),M=('修改3+a',''))
def valid(x):
    return x.isprintable() and x==x.strip() and all(ud.category(c)[0] not in 'MCZ' and ud.bidirectional(c) not in ('RLE','LRE','RLO','LRO','PDF','BN') for c in x) and x not in ('~','�')
def full():
    bank=generate();out={}
    for part,(left,right) in environments().items():
        wait_room()
        hist=Counter();hist3=Counter();best={};h=hashlib.sha256()
        for k,w in enumerate(bank):
            if k%10000==0:wait_room()
            costs=counts(left+w+right)
            good=valid(w)
            val=(max(costs),sum(costs))
            tri=(max(costs[0],costs[2],costs[3]),sum(costs)-costs[1])
            h.update(json.dumps([w,costs],separators=(',',':')).encode()+b'\n')
            if good:
                hist[val[0]]+=1;hist3[tri[0]]+=1
                tag=script(w)
                for mode,loss in [('all',val),('modern',tri)]:
                    key=mode+' '+tag
                    candidate=(loss,len(w),w,costs)
                    if key not in best or candidate<best[key]:best[key]=candidate
        out[part]=dict(left=left,right=right,hist=hist,hist3=hist3,top=best,digest=h.hexdigest(),tested=len(bank))
        print(part,len(bank),min(hist),min(hist3),flush=True)
    write(Q/'neighbors.json',out)
def proposed():
    pool=get(P18/'proposals/pool.json');rows=[]
    for k,m in meanings().items():
        l,r=environments()[k[0]]
        for lang,w in pool[k].items():
            val=ct(l+w+r);bare=ct(w)
            rows.append(dict(id=k,meaning=m,origin=lang,sign=w,script=script(w),bare=bare,inside=val,worst=max(val),new=max(val[0],val[2],val[3]),usable=valid(w)))
    write(Q/'candidates.json',rows)
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n');w.writerow(['id','meaning','source','suggestion','script',*NAMES,*['packet '+n for n in NAMES],'max','max without cl100k','clean'])
    for a in rows:w.writerow([a['id'],a['meaning'],a['origin'],a['sign'],a['script'],*a['bare'],*a['inside'],a['worst'],a['new'],a['usable']])
    save(Q/'candidates.csv',s.getvalue())
    print(len(rows),'proposals',len({r['origin'] for r in rows}),'languages')
if __name__=='__main__':
    if 'full' in sys.argv:full()
    else:proposed()
