"""Apply all candidates in their real neighbourhoods. No spaces artificially added."""
from lexical import contexts
from meanings import pool
from counters import counts,NAMES
from synthesize import B
from pathlib import Path
from collections import Counter
import re,json,csv,sys,random
LANG="English Short Chinese Kanji Kana Korean German Spanish Vietnamese Turkish Arabic Hindi Latin Math Code Punctuation Digit Emoji".split()

def measure():
    rows=json.loads((B/"candidates.json").read_text(encoding="utf8"))
    pairs={}
    for w in pool():
        matches=contexts(w)
        if not matches:
            matches=[("Atlas 418 "," trace before pagination"),("Cedar "," Flint"),("Only "," after inspection"),("release "," at 17:40")]
        pairs[w]=[(a[-36:],b[:36]) for a,b in matches[:8]]
    ranked={}
    with (B/"measurements.csv").open("w",encoding="utf8",newline="") as f:
        out=csv.writer(f,quoting=csv.QUOTE_ALL,lineterminator="\n")
        out.writerow(["meaning","class","language","candidate","sites",*NAMES,"worst","max_delta","one_all","example"])
        for w in pool():
            *opts,kind=rows[w].split("|")
            assert len(opts)==17,(w,len(opts))
            context=pairs[w]
            base=[counts(a+b) for a,b in context]
            items=[]
            for lang,s in zip(LANG,[w]+opts):
                costs=[[v-g for v,g in zip(counts(a+s+b),x)] for (a,b),x in zip(context,base)]
                avg=[round(sum(z)/len(z),4) for z in zip(*costs)]
                mx=max(map(max,costs))
                perfect=mx<=1 and max(counts(s))<=1
                out.writerow([w,kind,lang,s,len(context),*avg,max(avg),mx,int(perfect),context[0][0]+"[]"+context[0][1]])
                if s and s.strip()==s and not re.search(r"[\n\t|]",s):
                    items.append(dict(sign=s,lang=lang,cost=avg,worst=max(avg),one=perfect))
            ranked[w]=sorted(items,key=lambda x:(x["worst"],not x["one"],sum(x["cost"]),x["lang"]!="English"))
    (B/"ranked.json").write_text(json.dumps(ranked,ensure_ascii=False),encoding="utf8")
def assign():
    ranked=json.loads((B/"ranked.json").read_text(encoding="utf8"))
    chosen={}
    reserved=set(ranked)
    used=set()
    for w,items in ranked.items():
        item=next(x for x in items if x['sign'] not in used and (x['sign']==w or x['sign'] not in reserved))
        used.add(item["sign"])
        chosen[w]=item
    print("selected",Counter(x["lang"] for x in chosen.values()),"one",sum(x["one"] for x in chosen.values()))
    (B/"selected.json").write_text(json.dumps(chosen,ensure_ascii=False,indent=1),encoding="utf8")
if __name__=="__main__":
    measure()
    assign()
