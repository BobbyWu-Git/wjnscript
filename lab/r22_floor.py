"""Conditional limit for fixed arguments. Each mark has an uncharged semantic oracle in the most optimistic case."""
from r22_live import *
from r14_ideal import solve
from r11_summary import blind
from r8_report import save
from collections import Counter
import tiktoken,itertools,math
def run():
    j=page();ms=j["messages"]
    t=get(O/"triple/sender.json")["answer"][-1];ls=parse(t,len(ms));assert all(ls)
    counts0=Counter();allargs=[];flat=[];data=[]
    for i,s in enumerate(ls):
        seq=re.findall(r'(?:^| )(\d{3}) (.+?)(?= \d{3} |$)',s)
        assert ' '.join(h+' '+v for h,v in seq)==s,(i,s)
        counts0.update(k for k,v in seq)
        allargs.extend(v for k,v in seq);flat.append(' '.join(v for k,v in seq))
        data.append(seq)
    base=ct('\n'.join(ls));naked=ct('\n'.join(flat));guards=[literal(m) for m in ms]
    notice=ct('\n'.join((l+' '+g).rstrip() for l,g in zip(ls,guards)))[0]-base[0]
    joined=ct('\n'.join((l+' '+g).rstrip() for l,g in zip(flat,guards)))
    original,ex=solve(flat)
    # Exact addresses given to both desks free of charge except for a one- or two-token lookup.
    for row in ex:
        row['total']=row['ordinary']*2+notice
    short=min(ex,key=lambda v:v['total'])
    expected=2*original+notice
    print("markers",counts0,"full",base[0]*2+notice,"no grammar",naked,joined,"ideal",short["total"],'no boundaries',expected)
    u=get(O/'ultra/score.json')
    # Allow even arbitrary noncontiguous copies of previously seen tokens free, charging just first occurrences.
    tok=tiktoken.get_encoding('o200k_base')
    bank=set(t for v in flat for t in tok.encode_ordinary(v))
    n=len(bank)
    z=dict(occurrences=counts0,written=base,read_fee=notice,free_header_written=naked,free_header_read=joined,novel=n,baseline=expected,exact=ex)
    write(O/'fixed-arguments.json',z)
    return z
def summary():
    z=run()
    lines=['# Short natural messages','',
        'Four independent writers produced ten-turn dialogues without seeing the grammar. The first calendar assignment returned no text. The other topics were an album app, paper proofs, a puppet show and puzzle editing. A fourth distinct topic was added after the missing reply. The test contains all four available conversations and is practice only. The three arms see the same four premises and the same 40 messages, in one page.','',
        '| Arm | Write | Read | Both | Correct | All client tokens | Credit equivalent |','|---|---:|---:|---:|---:|---:|---:|']
    for k in ('normal','ultra','triple'):
        if not (O/k/'score.json').exists():
            lines.append('| '+k+' | — | — | — | Missing | — | — |');continue
        test(k,G if k=='triple' else '')
        v=get(O/k/'score.json')
        lines.append(f'|{k}|{v["write"][0]}|{v["read"][0]}|{v["total"][0]}|{v["right"]}/40|{v["bill"]["cli"]:,}|{v["bill"]["credits"]:.3f}|')
    w=z['free_header_written'][0];r=z['free_header_read'][0];x=min(v['total'] for v in z['exact']);u=get(O/'ultra/score.json')['total'][0]
    lines+=['',f'The sender uses one three-digit group for actor and time, event and connection to the next thought. The arguments can be arbitrary text. {sum(z["occurrences"].values())} groups occurred, {len(z["occurrences"])} distinct. The digits themselves cost one on three of the four counters. A leading or trailing space may cost extra. A group within ordinary text can resemble a measurement, so the packet contract matters. Programmatically removing all these groups, even where that leaves the meaning undecidable, leaves {w} written and {r} read. The threshold is {math.floor(.7*u)} to consider a fresh evaluation, {math.floor(.4*u)} for the practice target.','',
           '## What is proved','',
           f'Freeze these particular residual arguments and each line’s o200k token boundaries. Give every actor, event, relation and line break to both endpoints free of charge. Each literal token costs one. Grant both endpoints an unlimited address book of every earlier contiguous token span, across conversations, without charging for any definition. One token may select any matching span of length at least two. Protect the {z["read_fee"]} literal notice tokens. This grammar still needs {x} combined tokens. That is the best of the 24 fixed contracts. Every parse consists of either a literal or such a span followed by another legal suffix. Minimizing cost over all first actions and proceeding by induction proves optimality under the stated rules. The earlier exhaustive checker tested the recurrence on 1,008 tiny cases.','',
           f'Even the extreme diagnostic of charging only distinct argument token IDs and giving away every repeat and its position would require {z["novel"]} per side, plus notices, on this source. None of these numbers limits another representation, invented words, deeper inference, or a different collection of topics. They locate the remaining cost in the arguments themselves.','',
           '[Exact parsing costs](fixed-arguments.json) · [Messages](practice.json) · [Book](root.json) · [Sender](triple/sender.json) · [Controls](ultra/archive.json)']
    save(O/'RESULTS.md','\n'.join(lines))
if __name__=='__main__':summary() if 'report' in sys.argv else run()
