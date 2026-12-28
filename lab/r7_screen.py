"""Screening probes only, never included in job totals."""
from r5_cases import put,sha,encode,ask,Path,get
ROOT=Path("round7")
BASE=" Use plain full sentences for people, warnings, prohibitions, permissions, irreversible steps and uncertainty. Preserve exact names, numbers, units and exceptions. No invented codes."
IDEAS={
"delta":"Between agents send only what changes the next action. Skip anything already known or unchanged.",
"pointer":"Use the shortest shared reference instead of pasting evidence. Include what the recipient cannot retrieve.",
"shape":"Ask for the answer format you need. When answering, send the requested value alone if that is enough.",
"open":"Start with Do, Done, Ask, Block or Change, then the object and any essential condition. Leave defaults out.",
"reuse":"Reuse a shared name. Send only its changed value and consequences.",
"notes":"Treat work notes like private messages. Keep only the next operation or the first unexpected result. Skip progress.",
"splice":"Send the exact fragment the receiver can use directly. No surrounding words or duplicate description.",
"branch":"Send the next decision and what would reverse it together to avoid a follow-up.",
"test":"Write one acceptance check that the next agent can also act on. Skip the surrounding story.",
"reopen":"State the decision and only the condition that reopens it. Drop settled debate."}
PROBES=[
("An agent asked which of the Oak, Ash and Fern rows won. Your private scores were Oak 16, Ash 47 and Fern 18. Higher wins. Write just your message to that agent.",["Ash"]),
("A build reviewer already saw the faulty entry in print.ini line 8 and needs the replacement. Current width=90, correct width=74. Write your response to the reviewer.",["74"]),
("Your private work note follows the successful proof check. The next operation is to pack crate M8. Write your note.",["pack","M8"])]
def probe(design,i,guard):
    p=ROOT/"screen"/f"{design}-{i}.json"
    if p.exists():return
    intro=IDEAS[design]+BASE
    prompt=intro+"\n"+PROBES[i][0]
    guard(p.name)
    a,u=ask("gpt-6.2-sol",prompt)
    put(p,encode(dict(digest=sha(prompt),answer=a,usage=u)))
if __name__=="__main__":
    from counters import counter
    count=counter("o200k_base")
    for d in IDEAS:
        a=[]
        for i,(s,_) in enumerate(PROBES):
            doc=get(ROOT/"screen"/f"{d}-{i}.json")
            assert doc["digest"]==sha(IDEAS[d]+BASE+"\n"+s)
            a.append(doc["answer"])
        print(d,count(IDEAS[d]+BASE),sum(map(count,a)),sum(all(v.lower() in x.lower() for v in q[1]) for q,x in zip(PROBES,a)),a)
