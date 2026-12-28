"""Final two bounded micro sweeps. Keep disputed cases verbatim. Drops never train these edits."""
from line_search import *
from matrix import shorten,key,RULES

LOCK={0,1,15,22}
def spell(text,phase,i):
    if phase==4:
        return shorten(text,i+1)
    variants=[
       (r"\.$",""),
       (r" +([,/;:])",r"\1"),
       (r"(?<=\d) +(?=\%)",""),
       (r"(?<=\d) (?:minutes|minute)\b"," min"),
       (r"(?<=\d) (?:seconds|second)\b"," s"),
       (r"(?<=\d) (?:kilometers|kilometres)\b"," km"),
       (r"(?<=\d) (?:metres|meters)\b"," m"),
       (r"(?<=\d) (?:liters|litres)\b"," L"),
    ]
    return re.sub(*variants[i],text)
def sweep(phase):
    base=allrows("front" if phase==4 else "micro4")
    ultra=allrows("ultra")
    for j in LOCK:base[j]=ultra[j]
    allopts=[]
    for j,s in enumerate(base):
        rows=[s]
        for i in range(8):
            t=spell(s,phase,i)
            if j not in LOCK and max(price(t))<max(price(s)) and numbers(t)==numbers(s):
                rows.append(t)
            else:rows.append(s)
        # For every line, search combinations of all compatible improvements.
        joined=s
        if j not in LOCK:
            for i in range(8):
                t=spell(joined,phase,i)
                if max(price(t))<max(price(joined)) and numbers(t)==numbers(s):joined=t
        allopts.append(rows+[joined])
    grid=[[price(x) for x in dict.fromkeys(row)] for row in allopts]
    (B/f"grid{phase}.json").write_text(json.dumps(grid)+"\n")
    for i in range(8):
        label=f"micro{phase}"+chr(97+i)
        rows=[r[i+1] for r in allopts]
        write(label,rows)
        print(label,summary(label))
    winner=[min(row,key=lambda t:(max(price(t)),sum(price(t)))) for row in allopts]
    label=f"micro{phase}"
    write(label,winner)
    print(label,summary(label),counts("\n".join(winner[:20])))
if __name__=="__main__":
    for i in (4,5):sweep(i)
