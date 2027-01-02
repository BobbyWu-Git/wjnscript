"""Best possible native exact-copy parse under a generous address model.
No term definition, attention or reset recovery cost is included in the lower envelope.
"""
from r13_copy import *
def spans(items):
    # Enumerate earlier contiguous addresses and their exact longest shared prefixes.
    earlier=collections.defaultdict(list);out=[]
    for turn,words in enumerate(items):
        row=[]
        for k,x in enumerate(words):
            options=[]
            for y,j in earlier[x]:
                other=items[y];end=0
                while k+end<len(words) and j+end<len(other) and words[k+end]==other[j+end]:end+=1
                options.append((y,j,end))
            row.append(options)
        for j,key in enumerate(words):earlier[key].append((turn,j))
        out.append(row)
    return out
def dp(words,prior,t,window,address,minimum,restricted=False):
    best=[0]+[10**8]*len(words)
    choice=[None]*(len(words)+1)
    ways=[1]+[0]*len(words)
    for i,options in enumerate(prior):
        seq=[(1,1,None)]
        for j,k,m in options:
            if t-j>window:continue
            for n in range(minimum,m+1):
                if restricted and n!=m:continue
                seq.append((n,address,(j,k,n)))
        for n,c,ref in seq:
            v=best[i]+c
            if v<best[i+n]:best[i+n]=v;choice[i+n]=(i,ref)
            ways[i+n]+=ways[i]
    end=len(words);decoded=[]
    while end:
        i,ref=choice[end];decoded.append((i,end,ref));end=i
    return best[-1],ways[-1],decoded[::-1]
def solve(lines,norm='exact'):
    import tiktoken
    enc=tiktoken.get_encoding("o200k_base")
    pages=[enc.encode_ordinary(line) for line in lines]
    pre=spans(pages);rows=[]
    for window,addr,n in itertools.product([1,5,10,50],[1,2],[2,3,5]):
        cost=0;ways=1;refs=0
        for t,(w,q) in enumerate(zip(pages,pre)):
            price,size,seq=dp(w,q,t,window,addr,n)
            cost+=price;ways*=size
            copy=[]
            for i,e,x in seq:
                if x is None:copy.extend(w[i:e])
                else:
                    y,j,k=x;copy.extend(pages[y][j:j+k]);refs+=1
            assert copy==w
        rows.append(dict(window=window,address=addr,minimum=n,ordinary=cost,paths=str(ways),refs=refs))
    return sum(map(len,pages)),rows
def main():
    data=[]
    u,g,guesses=actual()
    for name,lines in [('ultra',u),('normal',parse(controls("normal")[0]["answer"][-1],50))]:
        c0,rows=solve(lines)
        guard=sum(ct(x)[0] for x in g)
        for v in rows:v.update(original=2*c0+guard,minimum_traffic=2*v["ordinary"]+guard,letters=name,guard=guard)
        data+=rows
        print(name,c0,guard,min(v['minimum_traffic'] for v in rows),data[-6]['original'])
    write(root('r14')/'ideal.json',data)
if __name__=="__main__":main()
