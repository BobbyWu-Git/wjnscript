from r13_practice import *
def trained(j,wire,book=""):
    return consume(j,wire,book).replace("Keep ownership,", "Transcribe every code fragment and configuration exactly, including the text inside backticks. Keep ownership,")
def second(a,live=False):
    s,_,t=controls(a)
    p=P/a/'fixed-reader'
    j=conversation()
    rx=ask(p/'reader.json',trained(j,t['wire']),live)
    log=dict(wire=t['wire'],actual=recover(t['wire'],rx['answer'][-1]))
    if live:write(p/'log.json',log)
    else:assert get(p/'log.json')==log
    rows=list(zip(j["messages"],log["wire"],log["actual"]))
    return fair(rows,p/"grades",live)
if __name__=="__main__":
    for a in ("normal","ultra"):
        r=second(a,True)
        print(a,r["right"],r["n"],r["retried"])
