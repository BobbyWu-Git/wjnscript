"""Fixed family of 50 observations. A repeated date or integer must be recovered in full."""
from r18_decimal import *
from datetime import date,timedelta
import itertools
def runs():
    rng=random.Random(6018)
    start=date(2026,12,29)
    result=[]
    for tag in ['rising','reused','unrelated']:
        if tag=='rising':ds=[i+(i//6)*2 for i in range(50)];ns=[427193+i*3+(i//4) for i in range(50)]
        if tag=='reused':ds=[rng.choice([0,1,7,12,26]) for i in range(50)];ns=[rng.choice([427193,572179,816246,500220]) for i in range(50)]
        if tag=='unrelated':ds=[rng.randint(-1000,2000) for i in range(50)];ns=[rng.randint(100000,999999) for i in range(50)]
        xs=[start+timedelta(days=k) for k in ds]
        source=list(zip(xs,ns))
        for time,ids in itertools.product(['full','since-start','since-last','name'],['full','since-first','since-last','name']):
            active=[{},{}];received=[{},{}]
            records=[];prev=None;initial=None
            for i,(x,y) in enumerate(source):
                cols=[]
                for h,(v,mode) in enumerate([(x,time),(y,ids)]):
                    if mode=='full':s=str(v)
                    elif mode=='name':
                        if len(active[h])>=26 and v not in active[h]:s=str(v)
                        elif v in active[h]:s=active[h][v]
                        else:
                            active[h][v]=chr(65+len(active[h]))
                            s=active[h][v]+'='+str(v)
                    elif i==0:s=str(v)
                    else:
                        val=v-(initial[h] if mode in ('since-start','since-first') else prev[h])
                        s=str(val.days if h==0 else val)
                    cols.append(s)
                records.append(' '.join(cols));prev=(x,y)
                if i==0:initial=prev
            decoded=[]
            for i,line in enumerate(records):
                a=[]
                for h,(v,mode) in enumerate(zip(line.split(),[time,ids])):
                    if mode=='name' and '=' in v:
                        name,v=v.split('=');received[h][name]=v
                    elif mode=='name':v=received[h].get(v,v)
                    if i==0 or mode in ('full','name'):value=date.fromisoformat(v) if h==0 else int(v)
                    else:
                        base=decoded[0 if mode in ('since-start','since-first') else i-1][h]
                        value=base+(timedelta(days=int(v)) if h==0 else int(v))
                    a.append(value)
                decoded.append(tuple(a))
            assert decoded==source
            c=ct('\n'.join(records))
            result.append(dict(case=tag,dates=time,ids=ids,cost=[2*x for x in c],first=records[:4]))
    return result
def report():
    data=runs()
    write(P18/'numbers.json',data)
    check=['[iw8n是l','000','42','427','999','427193','2026-12-29','未','待','完','→','禁','послезавтра','の','を','して','です','ない','finished','fnsht']
    sample={w:ct(w) for w in check}
    write(P18/'examples.json',sample)
    lines=['# A number can carry three decisions','',
           '| 40 practice turns | Writer | Reader | Both | Both on Qwen | Correct | Exact accounts | Book ×2 | Whole client |','|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for m in ('digits','letters','words'):
        trial(m)
        v=get(D/m/'score.json')
        lines.append(f'| {m} | {v["write"][0]} | {v["read"][0]} | {v["total"][0]} | {v["total"][2]} | {v["right"]} | {40-len(v["read_diff"])} | {2*v["book"][0]} | {v["bill"]["cli"]:,} |')
    lines+=['| one glyph for a triple | — | — | — | — | unavailable | — | 36,774 | — |',
            '| R17 two roots, separate comparison | 200 | 231 | 431 | 483 | 40 | 40 | 60,290 | 104,388 |',
            '', 'Three decimal digits encode subject, status and action. A prefix switches the upper halves of two slots. Evidence is a separate sign and its actual quantity stays literal. For example 427 selects train timetable, revised, request an explanation. Leading zeroes are mandatory. All 1,000 padded triples cost 1 / 1 / 3 / 1 tokens. All 4,000 information combinations were round-tripped by program in each grammar. An independent Astra writer and reader used the book directly. The pair never saw the program expansion. These 40 are the same composition exercise as R17. Only 38 use a packet.','',
            '**Actual error.** All printed digits and all 40 English receipts were exact. The frozen checker scored decimal 36 because it took the slash and colon between a triple and a quantity as part of a fraction or clock value. See turns 10, 11, 16 and 32. The score stays 36. A fresh variant substituted 記 and 分, both one token in context, from the multilingual proposals. Its sender request was declined and was not repeated. The single-glyph sender returned an error event and has no usable bill or action score. These two arms remain unknown. The earlier two-root grammar binds different meanings and is shown for reference only.','',
            'Words use three explicit mnemonics. Letters use three one-character signs. Decimal costs less than letters on three counters and more on Qwen. Against ultra 1,473, the valid letters save 64.49% before setup. The letter book costs 1,274 for two desks and recovers that against ultra payload after 54 messages at the same mix. Full client was 45,464 against normal 45,580 on this one pair. Client token counts include the listening account. They do not imply lower credit equivalents or a general win.','',
            'Each scheme cuts both sides if used directly. For 1,000 equiprobable triple meanings a fixed-width alphabet of 1,000 symbols needs at least one symbol per side. Decimal meets that restricted lower bound on three makers for the triple alone. A fixed-width sequence on ten individual digit tokens requires three. This is not a bound for other signs or the full packet.','',
            '## Calendar and identifier tests','','Each row below is 50 machine-generated date and six-digit identifier pairs. First values and inline definitions count. The shared interpretation is assumed. Both boundaries pay for the same text. No Astra accuracy claim. The beginning of the conversation is its first observed date. First date 2026-12-29 for the rising sequence. Parsing uses the ordered packet sequence and detects no missing packet itself. The client would need a checked checkpoint after a gap.','',
            '| Series | Baseline | Best date rule | Best identifier rule | Best both | All counters |','|---|---:|---|---|---:|---|']
    for k in ('rising','reused','unrelated'):
        rows=[v for v in data if v['case']==k];best=min(rows,key=lambda z:(z['cost'][0],max(z['cost'])))
        lines.append(f'| {k} | {rows[0]["cost"][0]} | {best["dates"]} | {best["ids"]} | {best["cost"][0]} | {best["cost"]} |')
    lines+=['','[All 48 cases](numbers.json) · [Frozen controls](decimal/fixed.json) · [Direct decimal read](decimal/digits/archive.json) · [Repaired mapping, no live result](repair/chosen.json)','',
            '## Examples on pinned counters','','| Form | o200k | cl100k | Qwen | DeepSeek |','|---|---:|---:|---:|---:|']
    for s,v in sample.items():lines.append('| '+chr(96)+s+chr(96)+' | '+' | '.join(map(str,v))+' |')
    save(P18/'RESULTS.md','\n'.join(lines))
    print(lines[2:8])
if __name__=="__main__":report()
