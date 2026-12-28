import re,sys,json,hashlib,csv
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from synthesize import B,source
from quiz import ask
from counters import counts,NAMES
CORE="""goal 目 目标 goal G @ aim 目的
done 成 已完 done OK + 済
blocked 阻 受阻 blocked blk # 止
because 因 由于 because bc : 由
if 若 如 if when ? もし
then 则 就 then so > 故
must 须 必 must req ^ 要
forbid 禁 勿 forbid no ! 不
unknown 未 未知 unknown unk ? 不明
source 据 来源 source src @ 元
before 先 前 before pre < 前
next 继 下步 next nxt + 次
risk 险 风险 risk rsk ~ 危
ask 问 请 ask Q ? 問
fact 实 事实 fact f = 実
state 态 现 state now . 今
order 序 依次 order seq > 順
negation 非 不 not no ! 無
quantity 量 数 amount qty # 数
confidence 信 置信 sure conf % 確
result 果 结果 result res + 結
set 集 组 set grp {} 群
relation 系 关系 relation rel : 関
change 改 更改 change chg ~ 変
remove 删 移除 remove rm - 除
add 增 加 add plus + 足
implication 则 推出 implies so => →
evidence 证 依据 evidence ref @ 証
limit 限 上限 limit cap < 枠
choice 或 二选 or alt | 又
and 且 并 and all & 共
equal 等 等于 equal eq = 同
minimum 至 至少 minimum min >= ≥
maximum 限 至多 maximum max <= ≤""".splitlines()
def lines():
    return [row[1] for i in range(6) for row in source(i)]
def lexemes():
    words=Counter(w.lower() for s in lines() for w in re.findall(r"(?<![a-zA-Z0-9])[A-Za-z]+(?![a-zA-Z0-9])",s))
    return sorted(words,key=lambda w:(-words[w],w))[:300]
def translate(n):
    path=B/f"vocab{n}.txt"
    if path.exists():return
    prompt="""For this list of English words taken from fictional agent job handovers, supply candidate translations for lexical measurement. Return exactly one line per word same order. Each line exactly 5 whitespace-separated fields: original English word, shortest recognizable ASCII abbreviation (word itself if needed), Chinese equivalent (one or two simplified characters), closest ONE symbol as mnemonic shorthand (never whitespace), one compact non-Latin alternative (Japanese kana, Korean, Greek, Arabic etc). For articles or particles use best contextual approximation. No commas, no headings, no markdown, no tools. Do not omit anything.\n"""+" ".join(lexemes()[n*60:n*60+60])
    reply,_=ask("gpt-6.3-astra",prompt)
    path.write_text(reply+"\n",encoding="utf8")
    print(path,flush=True)

def contexts(word):
    p=re.compile(r"(?<![a-zA-Z0-9])"+re.escape(word)+r"(?![a-zA-Z0-9])",re.I)
    results=[]
    for s in lines():
        for m in p.finditer(s):
            results.append((s[:m.start()],s[m.end():]))
    return results
def trial(pairs,candidates):
    # For a given counter, compare total length over all occurrences in whole lines.
    base=[sum(v) for v in zip(*(counts(a+b) for a,b in pairs))]
    rows=[]
    for t in dict.fromkeys(candidates):
        values=[sum(v) for v in zip(*(counts(a+t+b) for a,b in pairs))]
        delta=[round((v-x)/len(pairs),4) for v,x in zip(values,base)]
        rows.append((t,*delta,max(delta)))
    return rows
def build(core_only):
    if core_only:
        entries=[(s.split()[0],s.split()[1:]) for s in CORE]
    else:
        words=lexemes()
        raw=[s.split() for n in range(5) for s in (B/f"vocab{n}.txt").read_text(encoding="utf8").splitlines() if s.strip()]
        assert [s[0] for s in raw]==words and all(len(s)==5 for s in raw), [(w,s) for w,s in zip(words,raw) if w!=s[0] or len(s)!=5]
        entries=[(s[0],[s[2],s[0],s[1],s[3],s[4]]) for s in raw]
    stem="core" if core_only else "vocabulary"
    with (B/(stem+".csv")).open("w",encoding="utf8",newline="") as f:
        writer=csv.writer(f,quoting=csv.QUOTE_ALL,lineterminator="\n")
        writer.writerow(["meaning","trials","candidate",*NAMES,"worst","minimax","sample"])
        for w,options in entries:
            if core_only:
                pairs=[("",t) for t in [" Atlas 418", " 排队6ms"," page24"," 时钟偏差12秒"," Juniper 180"]]
                pairs += [(a,b) for a,b in [("Juniper 180","24"),("单排30次","全过"),("Cedar","Flint"),("东门","17:40"),("trace ","sort")]]
            else:pairs=contexts(w)
            rows=trial(pairs,options)
            winner=min(rows,key=lambda r:r[-1])[0]
            if core_only: print(w,winner,[(x[0],x[-1]) for x in rows])
            for r in rows:writer.writerow([w,len(pairs),*r,int(r[0]==winner),pairs[0][0][-20:]+"[]"+pairs[0][1][:20]])
if __name__=="__main__":
    if sys.argv[1]=="get":
        with ThreadPoolExecutor(2) as p:list(p.map(translate,range(5)))
    else:build(sys.argv[1]=="core")
