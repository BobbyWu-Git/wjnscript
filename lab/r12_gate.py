from r12_ruler import *
from r8_report import save
from r11_lang import pair_score
def compare():
    validate(False)
    ref={}
    for i,j in enumerate(packets("practice")):
        p=LAB/f"{i:02}-ultra"
        if not (p/'log.json').exists():continue
        r=get(p/'log.json')
        tx=answer0=get(p/'sender.json')['answer'][-1]
        lines=parse(tx,len(j['messages']))
        for m,s,w in zip(j["messages"],lines,r["wire"]):
            ref[(body(m),j["prior"])]=(s,w,literal(m))
    p=root('r12')/'search'
    rows=[]
    for k in range(4):
        items=sample(k+1)
        for f in (p/str(k)).glob('send*.json'):
            sent=get(f)['answer'].split("\n",1)
            if len(sent)<2:continue
            msg=parse_lines(sent[1],12);nums=0
            if not all(msg):continue
            x=[];y=[];z=[];u=[]
            for code,s in zip(msg,items):
                if s not in ref:continue
                old,wire,literal0=ref[s]
                x.append(code);y.append((code+" "+literal0).strip());z.append(old);u.append(wire)
                nums+=sum((number(s[0])-number(code)).values())
            total=lambda seq:ct("\n".join(seq))[0]
            ours=total(x)+total(y)
            ultra=total(z)+total(u)
            rows.append([k,int(f.stem[4:]),len(x),total(x),total(y),ours,ultra,round(ours/ultra,6),nums])
    rows.sort(key=lambda r:r[7])
    write(root('r12')/'gate.json',rows)
    out=["# History search on practice only","",
         "| Generation | Idea | Matched turns | Written | Read | Total | Ultra | Share | Missing numeric occurrences |",
         "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows:out.append("| "+" | ".join(map(str,r))+" |")
    out+=["","The prior largest gap was the history summary. The writers tried notation for revisions and scope. After the ruler changed, we repriced only already collected practice outputs. The comparison uses overlapping source texts and the same verbatim service notices. Development agents saw independent premises and knew they were trying to shorten the message. The full ultra comparator saw whole pages. This is a screening estimate, not a fresh result.",
          "","One last-generation proposal had no response. Five others have no blind read, so their size is descriptive only. No additional requests were made to complete that generation. Missing ultra pages 8 and 10 are excluded. Fewer than 70% of ultra's message tokens is a necessary practice condition before a sealed check. No sealed set was opened for this round."]
    save(root('r12')/'RESULTS.md',"\n".join(out))
    print(len(rows),rows[:3],len(ref))
if __name__=="__main__":compare()
