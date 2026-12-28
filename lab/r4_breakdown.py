"""Where the frozen notes budget went. Descriptive only. No case selection or tuning."""
from replay_round4 import *
from wjnfold import blocks,lines_of_body
from wjnnotes import NAME,OK
def breakdown():
    rows=[]
    for i in range(1,11):
        meta=checked(i); t=history(i); v=view(i)
        data=[s.strip() for _,cmd,_,lines,_ in blocks(t) if "Historical report. Closed jobs only." in "".join(lines)
              for s in lines_of_body(cmd,lines) if s.strip() and "Historical report. Closed jobs only." not in s]
        keep=[s for s in data if s in v]
        flags=collections.Counter(OK.search(s)[0].lower() for s in keep if OK.search(s))
        rows.append(dict(id=i,case=meta["topic"],archived_lines=len(data),visible=len(keep),markers=dict(flags),
                    archived_tokens=counts("\n".join(keep)),raw=meta["full_tokens"],notes=counts(v),
                    raw_bytes=len(t.encode()),store_bytes=len(fold(t.encode()))))
    print('rows',sum(x['archived_lines'] for x in rows),'kept',sum(x['visible'] for x in rows))
    print("marker hits",sum((collections.Counter(x["markers"]) for x in rows),collections.Counter()))
    for k in ('archived_tokens','raw','notes'):print(k,list(map(sum,zip(*(x[k] for x in rows)))))
    for k in ('raw_bytes','store_bytes'):print(k,sum(x[k] for x in rows))
    return rows
if __name__=="__main__":
    put(ROOT/"breakdown.json",encode(breakdown()))
