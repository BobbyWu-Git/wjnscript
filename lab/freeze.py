"""Safety fallback. The review predated the last blind read."""
from render import *
from line_search import numbers
ORIGINAL={1,2,6,16,21,23}
original=allrows("ultra")
rows=allrows("micro5")
for j,(a,b) in enumerate(zip(original,rows),1):
    if j in ORIGINAL or max(counts(b))>=max(counts(a)) or numbers(a)!=numbers(b):
        rows[j-1]=a
write("final",rows)
print("final",summary("final"),"unchanged",sum(a==b for a,b in zip(rows,original)))
print("practice and held-out segments",counts("\n".join(rows[:20])),counts("\n".join(rows[20:])))
