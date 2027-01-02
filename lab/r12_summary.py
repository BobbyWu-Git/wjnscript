"""Rebuild message, conversation, evidence and full-client tables from the exact first replies."""
from r12_race import *
from replay_round5 import credits
from r8_report import save
import zlib,statistics
from collections import defaultdict
def item_cost(text,n):
    lines=text.splitlines(keepends=True)
    if len(lines)!=n:
        return [[v//n+(i<v%n) for v in ct(text)] for i in range(n)]
    fees=[];prior="";prev=[0]*4
    for l in lines:
        prior+=l
        advance=ct(prior)
        fees.append([x-y for x,y in zip(advance,prev)]);prev=advance
    return fees
def client(x):
    u=x['usage']
    return Counter(wakes=1,cli=u["input_tokens"]+u["output_tokens"],credits=credits("Astra",u),seconds=x["seconds"],
                   input=u["input_tokens"],cached=u["cached_input_tokens"],output=u["output_tokens"],thinking=u["reasoning_output_tokens"])
def blind(predictor,prior,m):
    source=body(m)
    G=ct(literal(m))[0]
    # Count a restricted source varying decimal glyphs while preserving punctuation and widths.
    n=sum(c.isdecimal() for c in source)
    b=math.log2(55622)
    raw_bits=bits(prior,predictor,raw(m))
    ordinary=0 if source=="." else bits(prior,predictor,source)
    lower=2*n*math.log2(10)/b+G
    return dict(lower=lower,text_lower=lower+2/b,raw_est=2*raw_bits/b,meaning_est=2*ordinary/b+G,guard=G)
def rivals(sender,incoming):
    texts=incoming
    full="\n".join(texts)
    j=json.dumps(texts,ensure_ascii=False,separators=(',',':'))
    toon=f"[{len(texts)}]: "+",".join(json.dumps(t,ensure_ascii=False) for t in texts)
    a2a=json.dumps([dict(role="agent",parts=[dict(text=t)]) for t in texts],ensure_ascii=False,separators=(',',':'))
    return {name:[a+b for a,b in zip(ct(sender),ct(read))] for name,read in (("plain",full),("json",j),("toon",toon),("envelope",a2a))}
def build(stage):
    check(stage);main=root(stage)
    details=[];summary={a:Counter() for a in ARMS};other=defaultdict(Counter)
    blocked={int(p.stem) for p in (main/"blocked").glob("*.json")}
    excluded={j['conv'] for p,j in enumerate(packets(stage)) if p in blocked}
    discarded=defaultdict(Counter)
    for p,j in enumerate(packets(stage)):
        if p in blocked:
            for a in ARMS:
                for f in (main/'runs'/f"{p:02}-{a}").glob("*.json"):
                    if f.stem in ("reader","sender"):discarded[a].update(client(get(f)))
            continue
        n=len(j['messages'])
        forecasts0=predict(stage,p)
        judged=audit(stage,p,ARMS)
        stored=[dict(idx=i,conv=j["conv"],turn=m["num"],kind=m["kind"],**blind(pred,j["prior"],m),arms={}) for i,(pred,m) in enumerate(zip(forecasts0,j["messages"]))]
        for a in ARMS:
            r=turn(stage,p,a)
            src=r["sender"];dst=r["receiver"]
            t=summary[a]
            t.update(client(src));t.update(client(dst))
            tx="\n".join(src['answer']);rx="\n".join(r["mail"])
            if a=="normal":
                for k,v in rivals(tx,r["mail"]).items():other[k].update(dict(zip(NAMES,v)))
                other['DEFLATE'].update(written=ct(tx)[0],read=ct(rx)[0],bytes=len(zlib.compress(rx.encode())))
            ws=item_cost(tx,n);rs=item_cost(rx,n)
            t["written"]+=ct(tx)[0];t["read"]+=ct(rx)[0]
            t["instruction"]+=(ct(r["book"])[0] if r["book"] is not None else get("round9/ultra.json")["counts"][0])+ct(r["readerbook"])[0]
            t["exchange"]+=ct(send_prompt(j))[0]+ct(read_prompt(j)+rx)[0]+ct(tx)[0]+sum(ct(v)[0] for v in dst["answer"])
            t["rejected"]+=int(not r["framed"])
            rec=[]
            for i,m in enumerate(j['messages']):
                right=grade_line(r,i,judged[a,i])
                both=[v+b for v,b in zip(ws[i],rs[i])]
                t.update(dict(zip(NAMES,both)));t['right']+=right
                t["unknown"]+=int(judged[a,i] is None)
                t["semantic"]+=int(judged[a,i]==1)
                t["numeric_delivery"]+=int(not (number(raw(m))-number(r["mail"][i])))
                stored[i]['arms'][a]=dict(right=right,judged=judged[a,i],both=both,written=ws[i][0],read=rs[i][0])
                rec.append(dict(source=raw(m),received=r["reader"][i],notice=literal(m),wire=r["mail"][i],right=bool(right)))
            if a=='wjn':write(main/"archive"/f"{p:02}.json",dict(prior=j["prior"],records=rec))
        details.extend(stored)
    for a,t in summary.items():
        t["exchange"]+=t["instruction"]
        t["jobs"]=sum(all(q['arms'][a]['right'] for q in details if q['conv']==i) for i in range(8) if i not in excluded)
        assert t["written"]+t["read"]==t[NAMES[0]]
    data=dict(totals=summary,rows=details,screens=other,missing=sorted(blocked),excluded=sorted(excluded),discarded=discarded)
    write(main/'result.json',data)
    return data
def compact(stage):
    data=get(root(stage)/'result.json')
    out=["| Kind | Normal | Best rival¹ | Ours | Conditional floor² | Gap | Right, ours / normal |",
         "|---|---:|---:|---:|---:|---:|---:|"]
    gap=[]
    for k in TYPES+["Overall"]:
        rows=[x for x in data["rows"] if k=="Overall" or x["kind"]==k]
        n=len(rows)
        cost={a:sum(x['arms'][a]["both"][0] for x in rows)/n for a in ARMS}
        right={a:sum(x['arms'][a]["right"] for x in rows) for a in ARMS}
        b=min(ARMS[:-1],key=cost.get);lower=sum(x["lower"] for x in rows)/n
        delta=cost["wjn"]-lower
        if k!="Overall":gap.append((delta,k))
        out.append(f'| {k} | {cost["normal"]:.2f} | {b} {cost[b]:.2f} ({right[b]}/{n}) | {cost["wjn"]:.2f} | {lower:.2f} | {delta:+.2f} | {right["wjn"]} / {right["normal"]} of {n} |')
    return out,sorted(gap,reverse=True)
def show(stage):
    rows,gap=compact(stage)
    x=get(root(stage)/'result.json')
    s=x['totals'];a=s["wjn"];b=min(ARMS[:-1],key=lambda k:s[k][NAMES[0]])
    nn=len(x['rows']);count=8-len(x['excluded']);pages=12-len(x['missing'])
    label=[f'Incomplete. Pages {x["missing"]} were withheld from all comparisons after unanswered or refused requests. The paired figures cover only {nn}/96 messages. {count}/8 conversations have complete coverage. No whole-set conclusion is eligible. Partial receipts outside the paired set are retained separately.',''] if x['missing'] else []
    out=label+rows+["","¹ Shortest measured comparison arm for each category, even when it lost facts. Each cell counts new content on both model boundaries, o200k. The overall comparison selects one arm on the entire set. The elicited and PACT arms are prompt adaptations, not the authors’ systems.",
              "","² Fractional token equivalent for the mandatory literals and a hypothetical family in which every unprotected decimal digit can independently vary. This is conditional on those values being necessary and independent. It is not an estimate of the true distribution of these particular conversations. A negative gap would challenge the assumptions or signal losses. The gap is the observed cost minus this conditional number.",
              "",f'Largest gap: {gap[0][1]} ({gap[0][0]:.2f} tokens). Ours used {a[NAMES[0]]/s[b][NAMES[0]]:.2%} of {b} traffic and {a["cli"]/s["normal"]["cli"]:.2%} of the normal client tokens.',
              "","## What the desks spent","","| Arm | Written | Read | Messages right | Conversations right | All client tokens | Credits | Requests | Reasoning | Seconds | Setup | Unparsed grades |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for name,t in s.items():
        out.append(f'| {name} | {t["written"]} | {t["read"]} | {t["right"]}/{nn} | {t["jobs"]}/{count} | {t["cli"]:,} | {t["credits"]:.3f} | {t["wakes"]} | {t["thinking"]} | {t["seconds"]:.1f} | {t["instruction"]} | {t["unknown"]} |')
    out+=["","Credits are rate-card estimates using the observed cached/uncached split and all outputs. One request is one wake. Seconds sum overlapping round trips and include rate waits. Keys, judges and predictors are experimental overhead excluded equally. All legible actions written by the receiving model enter client output. Roles start afresh on each page.",
          "","## Counter check","","| Arm | o200k | cl100k | Qwen | DeepSeek | Semantic passes | Numbers at delivery | Rejected pages |","|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name,t in s.items():
        out.append("| "+name+" | "+" | ".join(str(t[k]) for k in (*NAMES,"semantic","numeric_delivery","rejected"))+" |")
    out+=["","## Extra transport screens","","Identical normal sender, different service wrappers. These are token screens only, with no added inference or claims of correct action. A binary store can compress bytes, but after expansion a normal reader still consumes every original text token.",""]
    for k,v in x["screens"].items():out.append(f"- {k} "+", ".join(f"{n} {v[n]}" for n in v))
    out+=["","## Guess and bound","","| Kind | Exact lower | Exact predictive length | Meaning lower | Sufficient description | Obligatory literal reads |","|---|---:|---:|---:|---:|---:|"]
    for k in TYPES:
        r=[v for v in x["rows"] if v["kind"]==k]
        out.append("| "+k+" | "+" | ".join(f'{sum(v[z] for v in r)/len(r):.2f}' for z in ("text_lower","raw_est","lower","meaning_est","guard"))+" |")
    extra=a["instruction"]/pages;gain=(s["normal"][NAMES[0]]-a[NAMES[0]])/nn
    out+=["","The exact predictive length is a surprise-code estimate for the whole string before compulsory duplication. The meaning estimate uses all ordinary source text plus the verbatim notice reads. Neither is an optimum. A separately varied neutral prefix adds one bit on each side to the conditional exact lower bound.",
          "",f'At the observed mean traffic difference the combined {extra:.1f} setup tokens for two roles would be paid back after '+(str(math.ceil(extra/gain))+" messages" if gain>0 else "no finite number of messages")+" if retained. Actual pages reload their instructions.",
          "","[Frozen selection](selection.json) · [Challenge](search/attack) · [Delivery logs](archive) · [Scores](result.json) · [Protocol](../PROTOCOL.md) · [Sources](../RIVALS.md)"]
    save(root(stage)/"RESULTS.md","\n".join(out))
    print(stage,b,gap[:3],[(k,t["right"],t[NAMES[0]],t["cli"]) for k,t in s.items()])
if __name__=="__main__":
    for stage in sys.argv[1:]:build(stage);show(stage)
