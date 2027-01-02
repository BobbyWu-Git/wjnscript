from r20_select import *
from r8_report import save
import statistics
def expand_pair_comparison():
    # Same feedback as generation 2 with all four maker counters retained.
    v=get(D20/'1/score.json')
    if not (D20/'3/grid.json').exists():search(3,v)
    best=get(D20/'3/grid.json')[0];third=get(D20/'2/grid.json')[0]
    print("four",best["total"],"three",third["total"],"same",best==third)
    if best==third:return
    direct(3,'live' in sys.argv)
def audit(g):
    v=direct(g,False)
    rows=get(D20/str(g)/'grid.json')
    assert v['keys']==rows[0]['keys']
    return v
def examples(g):
    j,d,ms,topics=dataset()
    v=get(D20/str(g)/"score.json")
    signs=get(D20/str(g)/'signs.json')
    z=get(D20/str(g)/"archive.json")["records"]
    out=['| Signal | Reader in full | Source of the five parts, in logical order |','|---|---|---|']
    for i,t in enumerate(topics):
        if t is None or not z[i]['right'] or z[i]['received']!=z[i]['source'] or z[i]['notice']:continue
        sig=z[i]['wire']
        if render(sig,v['shape'],v['keys'],d)!=z[i]['source']:continue
        tags=[]
        for c in v['shape']:
            if c=='N':tags.append(t[c]+' decimal');continue
            r=signs[c+str(t[c])]
            orig=r['proposal'][1] if r['proposal'] else r['script'].title()+' assigned'
            tags.append(chr(96)+r['sign']+chr(96)+' '+orig)
        out.append('| '+chr(96)+sig+chr(96)+' | '+z[i]['received']+' | '+' · '.join(tags)+' |')
        if len(out)==12:break
    return out
def report():
    rows=[audit(g) for g in range(3)]
    first=get(D20/'3/grid.json')[0]
    if first!=get(D20/'2/grid.json')[0] and (D20/'3/score.json').exists():rows.append(audit(3))
    lines=['# A shared sign language with no preferred script','',
        '| Generation | Writer | Reader | Both | Right | Invalid sends | Worst of four | Worst without cl100k | Both books | Whole client | Seconds | Credit equivalent |',
        '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for g,v in enumerate(rows):
        t=v['total'];b=v['bill']
        lines.append(f'| [{g}]({g}/archive.json) | {v["write"][0]} | {v["read"][0]} | {t[0]} | {v["right"]}/40 | {len(v["bad"])} | {max(t)} | {max(t[0],t[2],t[3])} | {v["book"][0]*2} | {b["cli"]:,} | {b["seconds"]:.1f} | {b["credits"]:.3f} |')
    lines+=['','On the 40 composed practice messages, generation 2 used 432 tokens, 70.67% under ultra’s 1,473 and one token more than the best 3,000-sign R17 pair. Both books together cost 1,176 vs 60,290. This means 46 messages to cover the book against ultra payload alone if it is read just once. With the full ultra instruction on its side, setup is already cheaper. Actual client tokens 45,295 vs 45,580 normal. Credit equivalents 7.157 vs normal 5.242, so there is no blanket bill saving. Cache hits vary. The two open messages escaped in full. The 38 controlled packets were read directly. This does not qualify for the open sealed suite.','',
            'Each position has its own alphabet. There are 10 subject, 20 predicate, 20 evidence and 20 follow-up entries, plus the decimal part. English is the reference rendering. It gives no priority to the signs. An item can be a mnemonic from a longer proposed term, an operator, or a freely assigned glyph. Arabic, Thai and Hebrew fragments are read in logical Unicode order. Visual order can differ across terminals.','',
            'Each generation priced all 24 ordered arrangements of two signs, a number, then two more signs. Generation 0 started with one-character cues from the proposals. Generation 1 made two greedy passes over every eligible scalar for each observed meaning, charging actual neighboring glyphs. It failed turns 20 and 27, substituting a Thai glyph for an Arabic one and inserting a space. Both sender failures survived into the listener outcome. Generation 2 retired each suspect at its original position and optimized without cl100k. The parallel control applied the same feedback with all four makers. This is a coordinate search, not a joint optimality proof. Only directly tested symbols on observed packets are known to have been read.','',
            f'The fixed-feedback four-maker search projected {first["total"]} versus {get(D20/"2/grid.json")[0]["total"]} without cl100k. Identical books share the same evidence when applicable. No claim of a language-family advantage follows from a difference in inventory size.','',
            '## Ten actual signals from the first multilingual pair','','The sign origins name the proposal language, not a claim that a single character translates a phrase. Order is continuation, predicate, quantity, subject, evidence.','',*examples(0),'',
            '## Ten after cost search and repair','','Order is continuation, predicate, quantity, evidence, subject. A generic assignment identifies script or punctuation only.','',*examples(2),'',
            '## Search population','',
            'Seven groups of four languages were commissioned. One group had no usable response. No retry. The six complete groups produced 1,965 proposals for 82 meanings, 21 to 24 per meaning. Proposals and endings are model suggestions, not translations certified by a native speaker. Distinct sources below include language families with extensive suffix and word composition. The sign selector can use a single glyph from a longer expression. The table also prices the entire suggestion in its packet.','',
            ', '.join(sorted({r['origin'] for r in get(Q/'candidates.json')}))+'.','',
            'The full shared file has 55,622 ordinary single-token forms, 22,206 visible without edge whitespace. Removing cl100k and testing the pinned tokenizers increased the pool to 64,703 and 28,747 respectively. All 64,703 strings were inserted into each of five slot environments and the counts shared across meanings occupying the same position. The corresponding receipts store histograms, best per-script candidates and a digest for replay. This is separate from actual adjacent-pair optimization, which requires individual safe nonnumeric signs. Its eligible inventories are 1,216 and 3,875. Coverage does not imply that every symbol is visually safe or understood by a model.','',
            '| Script | o200k | cl100k | Qwen | DeepSeek | Shared | Shared without cl100k |','|---|---:|---:|---:|---:|---:|---:|']
    counts0=get(Q/'scripts.json')
    for name,keys in [('Latin',['LATIN']),('Han',['CJK']),('Kana',['HIRAGANA','KATAKANA']),('Korean',['HANGUL']),('Cyrillic',['CYRILLIC']),('Arabic',['ARABIC']),('Greek',['GREEK']),('Symbols',['symbols'])]:
        lines.append('| '+name+' | '+' | '.join(str(sum(a.get(k,0) for k in keys)) for a in counts0[:6])+' |')
    lines+=['','Unlike an isolated decoded-vocabulary listing, these inventories use ordinary encode checks. Six extra round-trippable forms were present in the older byte-level enumeration. Their union is included to avoid losing an eligible candidate. This accounts for small differences from the supplied script census.','',
           '[Every suggested sign, isolated and in context](../r18/search/candidates.csv) · [Full search](../r18/search/neighbors.json) · [Astra source proposals](../r18/proposals) · [Chosen assignments](2/signs.json) · [Read the short book](2/book.txt) · [Grammar control](../r17/RESULTS.md)']
    save(D20/'RESULTS.md','\n'.join(lines))
if __name__=='__main__':
    if 'report' in sys.argv:report()
    else:expand_pair_comparison()
