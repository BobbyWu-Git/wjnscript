"""Practice. Unlimited one-token perfect contiguous addresses. The reference alphabet is deliberately unrealistically large."""
from r14_ideal import *
from r13_report import paired
from r8_report import save
from collections import Counter
import tiktoken,math
# Each entry describes a different information source at the receiving desk.
def banks(prior,pages,pred,kinds,t):
    h=pages[:t]
    def overlap(s):return len(set(pages[t]) & set(s))
    def select(fn):return [p for i,p in enumerate(h) if fn(i,p)]
    def counts(p):return list(map(str,p))
    def adjacent(p):return any(p[i:i+2] in [pages[t][j:j+2] for j in range(len(pages[t])-1)] for i in range(len(p)-1))
    def shuffle(h):return sorted(h,key=lambda p:-overlap(p))
    def same(i):return kinds[i]==kinds[t]
    return {
    "premise":[prior],"blind contemporaneous guess":[pred[t]],"all scheduled guesses":pred,
    "previous turn":h[-1:],"two speakers back":h[-2:-1],"initial commitment":h[:1],
    "same speech act":select(lambda i,p:same(i)),"other speech acts":select(lambda i,p:not same(i)),
    "last work order":select(lambda i,p:kinds[i]=='work order')[-1:],"all corrections":select(lambda i,p:kinds[i]=='correction'),
    "plans and open questions":select(lambda i,p:kinds[i] in ('plan','question')),
    "evidence and measurements":select(lambda i,p:kinds[i] in ('numeric data','finding')),
    "completed blocks":h[:t//10*10],"current block":h[t//10*10:],
    "all previous turns":h,"earlier half":h[:t//2],"latest half":h[t//2:],
    "one nearest by token overlap":shuffle(h)[:1],"least similar":shuffle(h)[-1:],
    "longest previous turn":sorted(h,key=len)[-1:],"shortest previous turn":sorted(h,key=len)[:1],
    "even distance":select(lambda i,p:(t-i)%2==0),"odd distance":select(lambda i,p:(t-i)%2==1),
    "past summaries":select(lambda i,p:kinds[i]=='history summary')}
def solve_fast(seq,bank):
    # Backward DP. Each bank line can be reused without restriction.
    avail=set()
    for s in bank:
        for i in range(len(s)-1):
            for j in range(i+2,len(s)+1):avail.add(tuple(s[i:j]))
    costs=[0]*(len(seq)+1)
    for i in reversed(range(len(seq))):
        costs[i]=1+costs[i+1]
        for j in range(i+2,len(seq)+1):
            if tuple(seq[i:j]) not in avail:break
            costs[i]=min(costs[i],1+costs[j])
    return costs[0]
def check():
    # Independent exhaustive tiny parser. Includes repeats and boundary cases.
    def walks(s,bank):
        if not s:return [0]
        paths=[1+x for x in walks(s[1:],bank)]
        for p in bank:
            for off in range(len(p)):
                for n in range(2,min(len(p)-off,len(s))+1):
                    if s[:n]==p[off:off+n]:paths.extend(1+x for x in walks(s[n:],bank))
        return paths
    total=0
    for n in range(6):
        for s in itertools.product([0,1],repeat=n):
            for b in itertools.product([0,1],repeat=4):
                w=walks(s,[b])
                d,z,_=dp(s,spans([b,s])[1],1,1,1,2)
                assert min(w)==d==solve_fast(s,[b]) and z==len(w)
                total+=1
    return total
def run():
    ntest=check()
    p=root("r14");u,g,f=actual();j=conversation();ms=j['messages']
    enc=tiktoken.get_encoding('o200k_base').encode_ordinary
    H=[enc(x) for x in u];F=[enc(x) for x in f]
    G=ct(joined(u,g))[0]-ct('\n'.join(u))[0]
    assert G==161 and sum(map(len,H))==1674
    b=[banks(enc(j['prior']),H,F,[m['kind'] for m in ms],i) for i in range(50)]
    def summary(names):
        z=[solve_fast(s,[p for name in names for p in b[i][name]]) for i,s in enumerate(H)]
        return dict(name=" + ".join(names),write=sum(z),read=sum(z)+G,total=2*sum(z)+G,each=z)
    ranked=sorted([summary([s]) for s in b[0]],key=lambda v:v['total'])
    assert len(ranked)==24
    mixes=[summary(a) for a in itertools.combinations([x["name"] for x in ranked[:4]],2)]
    best=summary(list(b[0]))
    assert min(v["minimum_traffic"] for v in get(p/'ideal.json') if v["letters"]=="ultra")==next(v['total'] for v in ranked if v["name"]=="all previous turns")
    assert best["total"]>3509*.7
    write(p/'memory.json',dict(arms=ranked,mixes=mixes,union=best))
    lines=['# How much can exact names and forecasts buy?','',
           f'Even with every bank together, the cheapest exact parse cost {best["write"]} written and {best["read"]} read, or {best["total"]} against 3,509 ({1-best["total"]/3509:.2%} saved). It misses 2,456. The forecast itself would cost another 584 tokens to write. No new model calls or test data.','',
           'This is a best case for replacing **contiguous token sequences**. Each occurrence of any already-known sequence costs one token regardless of its length or position. There are no definition, forecast, reset, instruction, lookup or attention fees. Even a selector that knows the next message perfectly is allowed. It cannot replace a first-time literal except by a matching shared sequence. Notices pass in full. The sender and reader both work directly in the reference language. If either needs expanded prose, substitute its original 1,674 or 1,835 for that side.','',
           '## Why this is a bound','',
           'Work in a fixed per-line o200k tokenization. Send a literal for one or a contiguous match of length at least two for one. No merging across actions. The empty suffix costs zero. Each admissible first action costs one plus the best cost of the suffix after it. The alternatives cover every first action and the suffix has no dependency on the chosen parse, so induction on remaining length proves optimality. A union contains every component’s actions. Counting more generous reference permissions can only decrease this minimum. The separate forward pass also counts distinct address parses, including dominated ones. The count of notices here is the difference between actual full and ordinary ultra text.','',
           f'An independent exhaustive walk checked optimal price and parse count on {ntest:,} binary target/history pairs. All 48 window/price/minimum combinations across two source styles reconstruct their input tokens. The two recurrences agree on unbounded previous lines. This proves a limit only under the stated cost model. Changing token boundaries, paraphrase, noncontiguous inference, new side information and predicting facts instead of strings are outside it. The source itself got 45/50 when read. No semantic result follows from exact token recovery.','',
           '| Bank or mix | Native writer | Native reader | Minimum total | Saving |','|---|---:|---:|---:|---:|']
    for v in ranked+mixes+[dict(best,name="Union of all 24")]:
        lines.append(f'| {v["name"]} | {v["write"]} | {v["read"]} | {v["total"]} | {1-v["total"]/3509:.2%} |')
    lines+=['','## Per kind','','These are optimistic exact costs on the same 50 practice turns. The fractional conditional stress floor charges the isolated notices and independent decimal digits. A lower envelope above the gate closes this family without commissioning readers.','',
            '|Kind|Turns|Ultra|Optimistic union|Conditional floor|Gap|','|---|---:|---:|---:|---:|---:|']
    for k in TYPES+["All"]:
        idx=[i for i,m in enumerate(ms) if k=="All" or k==m["kind"]]
        if not idx:continue
        def avg(fun):return sum(fun(i) for i in idx)/len(idx)
        low=avg(lambda i:len(enc(g[i]))+2*len(re.findall(r"\d",body(ms[i])))*math.log(10,55622))
        c=avg(lambda i:2*best['each'][i]+len(enc(g[i])))
        lines.append(f'|{k}|{len(idx)}|{avg(lambda i:2*len(H[i])+len(enc(g[i]))):.2f}|{c:.2f}|{low:.2f}|{c-low:.2f}|')
    lines+=['','[Inputs and prices](ideal.json) · [Detailed parses by bank](memory.json) · [Practice controls](../r13/RESULTS.md)']
    save(p/"RESULTS.md",'\n'.join(lines))
    print(lines[2],ntest)
if __name__=="__main__":run()
