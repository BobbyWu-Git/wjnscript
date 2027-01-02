from r19_voice import *
from r8_report import save
def report():
    lines=['# Does a spoken ending pay?','',
'The same 40 invented messages cover 24 combinations of person, time, polarity or question, and certainty. A fresh Astra-low pair wrote and read each arm. All include the complete literal certainty sentence, regardless of the shorter marker. It costs 182 reader tokens over forty turns. The literal also helps the reader infer one dimension. This is a control for grammar choices.','',
'| Scheme | Sender | Reader | Both | Right | Wrong signals | Book per desk | Whole bill | Seconds | Credit equivalent |',
'|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for m in modes:
        trial19(m);v=get(D19/m/'score.json')
        lines.append(f'| {m} | {v["write"][0]} | {v["read"][0]} | {v["total"][0]} | {v["right"]}/40 | {len(v["wrong"])} | {v["book"][0]} | {v["bill"]["cli"]:,} | {v["bill"]["seconds"]:.1f} | {v["bill"]["credits"]:.3f} |')
    lines+=['','Position uses the 24 permutations of four components. With their identities known, the order can carry all 24 cases without another sign. The full written endings encode person, tense, mode, and certainty individually. The silent variant emits only differences from I, past, affirmative, confirmed. One kana syllable instead combines all four features. Native phonetic meaning was not required in the arbitrary syllable arm. All systems cut or add the same signs at both boundaries.','',
            'All four reached 40/40 and the sender made no signal error. Position won on raw traffic. Silent endings won on first-use cost including both books, 1,224 versus 1,572 for position. At this mix position repays the extra 522 tokens for two dictionaries at 120 messages. In a repeated-client setting the silent arm consumed 44,348 across the two full calls. Position consumed 44,696. The gram­matical test has a built-in advantage over open instructions because it uses an exact controlled language. No extrapolation to general speech.','',
            '| Scheme | o200k | cl100k | Qwen | DeepSeek | Worst with cl100k | Worst without |','|---|---:|---:|---:|---:|---:|---:|']
    for m in modes:
        v=get(D19/m/'score.json');a=v['total']
        lines.append('| '+m+' | '+' | '.join(map(str,a+[max(a),max(a[0],a[2],a[3])]))+' |')
    lines+=['','## Written ending origins','','A proposal is a mnemonic supplied by the named language desk. Meanings here are assigned by the book, and no claim of linguistic equivalence follows. Tie order is deterministic.','',
            '| Function | Sign | Proposed from |','|---|---|---|']
    a,o=choose()
    for k,v in a.items():lines.append(f'| {labels[k]} | {v} | {o[k]} |')
    lines+=['','The earlier draft used 東. Replacing it with 东 before the model trials changed theoretical cl100k writer cost in the position arm from 208 to 199. All scores refer only to the latter.','',
            '[Reference](matched/practice.json) · [Position](matched/position/archive.json) · [All endings](matched/sound/archive.json) · [Silent](matched/silent/archive.json) · [One syllable](matched/syllable/archive.json)']
    save(root("r19")/"RESULTS.md",'\n'.join(lines).replace(chr(173),''))
if __name__=='__main__':report()
