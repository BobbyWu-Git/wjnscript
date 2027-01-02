"""Print the complete review queue in an inspectable format, without grouping unlike sources."""
from r27_summary import *
def review(stage,first=1,end=999):
    cases=get(D/stage/'inspect.json')
    raw=defaultdict(list)
    for n,d in enumerate(cases,1):
        if first<=n<=end:raw[d['conv'],d['turn']].append((n,d))
    for tag,items in raw.items():
        lead=items[0][1]
        print('%s.%s'%tag,lead['kind'],lead['source'])
        for n,v in items:
            print(n,v['id'],v['grade'],v['cost'],v['wire'],'=>',v['reply'] if v['reply']!=v['source'] else '[exact]')
def annotate(stage,designs):
    items=get(D/stage/'inspect.json')
    assert set(designs)==set(range(1,len(items)+1))
    lines=['# Reading and cost audit','',
          'Each number refers to the exact source, signal and response in [the review queue](inspect.json). Grades stay unchanged even when a review finds the discarded wording plausible. The source-is-facts condition can also introduce errors before compression.','',
          '| Case | Method | Turn | Both | Grade | Cause and response |','|---|---|---|---:|---|---|']
    for i,v in enumerate(items,1):
        lines.append(f'|{i}|{v["id"]}|{v["conv"]+1}.{v["turn"]}|{v["cost"]}|{v["grade"]}|{designs[i]}|')
    save(D/stage/'REVIEW.md','\n'.join(lines))
if __name__=="__main__":review(sys.argv[1],*map(int,sys.argv[2:]))
