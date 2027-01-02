"""Blind conditional guessing + coding bounds. All twelve pilot subjects are invented."""
from pathlib import Path
import json,math,collections,random,re,hashlib
ROOT=Path("round11")
TYPES=["work order","progress","finding","question","answer","failure report","plan","correction","disagreement","numeric data","code change","history summary"]
# Prior, canonical facts, natural source. Independent # characters are decimal draws.
PILOT=[
("A ceramics studio has two kilns and a trial glaze due for inspection.","Glaze ##. Nook must test tray ### after cooling. Do not fire it.","Please have Nook test tray ### after it cools. It's the sample for glaze ##. Do not fire it."),
("At the mountain railway a model track is being fitted for a show.","Arc fitted ## sleepers. ## remain. Gauge is uncertain.","Arc has fitted ## sleepers so far, with ## still on the bench. The gauge is uncertain."),
("A stage crew is tracking the source of a rumble in a rehearsal.","Rumble at cue ### with bass muted. Check lift ## next.","The rumble is still there at cue ### even with the bass muted. Check lift ## next."),
("A florist is checking an event order against an older sketch.","Does bay ## need ## stems or ##? No substitutions.","Does the current layout for bay ## call for ## stems or ##? No substitutions."),
("A film editor asked which take and which sound track to use.","Take ### with track ##. The end is unverified.","Use take ### and pair it with audio track ##. The end is unverified."),
("A game scoring service failed during a simulated match.","Save failed at turn ###. Map ## intact. Do not retry.","The save failed on turn ###, though map ## is still intact. Do not retry."),
("An observatory is scheduling a practice night on two instruments.","Align dish ## then scan field ###. Stop at ## minutes.","Start by aligning dish ##. After that scan field ###, stopping at ## minutes."),
("An archive desk is correcting the location in a public catalog draft.","Box ### belongs in aisle ## rather than ##. Keep the label.","Correction for box ###. It belongs in aisle ## rather than ##. Keep the label."),
("Two graphic designers disagree about why a proof looks dull.","Reject paper theory. Ink ## dull on both sheets. Recheck batch ###.","I disagree with blaming the paper. Ink ## looks dull on both sheets. Let's recheck batch ###."),
("A textile workshop compares submitted rolls and rejected rolls.","Lot #### has ### rolls and ## rejects. Recount pending.","For lot #### we received ### rolls and marked ## as rejects. A recount is pending."),
("A toy renderer needs a small change to avoid stalled frames.","Set budget_ms to ## in paint.py at line ###. Leave retries alone.","In paint.py change budget_ms to ## at line ###. Leave the retry path alone."),
("A ferry timetable was revised repeatedly while the dock changed.","Dock ## replaces ## after closure. Route ### open. Trip #### still unconfirmed.","After all three revisions we settled on dock ## in place of ## because of the closure. Route ### remains open. Trip #### is still unconfirmed.")]
def material(i):
    context,key,msg=PILOT[i];r=random.Random(970031+i)
    digits=[str(r.randrange(10)) for _ in range(key.count("#"))]
    def fill(s,d):
        it=iter(d);return re.sub("#",lambda _:next(it),s)
    meaning=fill(key,digits)
    values=digits[2:]+digits[:2] if i==0 else digits
    text=fill(msg,values)
    if i%2:text="Update. "+text
    return context,meaning,text,len(values)
def forecasts():
    return [{"id":str(i),"prompt":"Independent writing prediction on a fictional conversation. No tools or web. From what this receiver already knows, guess the exact next "+k+" in 2 to 4 natural English sentences. Then give a guess for the essential facts/actions as short clauses. Make specific plausible guesses even if unknown. Output only two lines, message first and facts second.\nReceiver knows: "+p[0]} for i,(p,k) in enumerate(zip(PILOT,TYPES))]
def bits(prior,guess,target):
    # Full support finite-alphabet backoff. The byte alphabet includes STOP = 256.
    # At each step mix observed continuations with the previous order, recursively.
    model=[collections.defaultdict(collections.Counter) for _ in range(9)]
    def add(prefix,ch):
        for k in range(min(8,len(prefix))+1):
            model[k][prefix[-k:] if k else b""][ch]+=1
    for s in [prior,guess]:
        b=s.encode()
        for j,t in enumerate([*b,256]):add(b[:j],t)
    L=0.;b=target.encode()
    for j,t in enumerate([*b,256]):
        p=1/257
        for k in range(min(8,j)+1):
            row=model[k][b[j-k:j]]
            p=(row[t]+2*p)/(sum(row.values())+2)
        L-=math.log2(p)
        add(b[:j],t)
    return L
def calculate():
    path=ROOT/"floor"
    out=[]
    for i,k in enumerate(TYPES):
        r=json.loads((path/(str(i)+".json")).read_bytes())
        forecast=r["answer"]
        if isinstance(forecast,list):forecast=forecast[-1]
        a,m,x,n=material(i)
        raw=bits(a,forecast,x);sem=bits(a,forecast,m)
        low=n*math.log2(10);bank=math.log2(55622)
        out.append(dict(kind=k,prior=a,meaning=m,text=x,raw_bits=raw,key_bits=sem,
                  raw_naive=bits(a,"",x),key_naive=bits(a,"",m),
                  raw_low=low+1,key_low=low,raw_tokens=2*raw/bank,key_tokens=2*sem/bank,
                  raw_floor=2*(low+1)/bank,key_floor=2*low/bank))
    return out
if __name__=="__main__":
    out=calculate();p=ROOT/"floor";(p/"measurements.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf8",newline="\n")
    fmt=lambda r:"| "+r['kind']+" | "+" | ".join(f"{r[k]:.2f}" for k in ('raw_floor','raw_tokens','key_floor','key_tokens'))+" |"
    means={k:sum(r[k] for r in out)/len(out) for k in out[0] if isinstance(out[0][k],float)}
    lines=["# How little could a message cost?","","| Kind | Text lower¹ | Text guess² | Meaning lower¹ | Meaning guess² |","|---|---:|---:|---:|---:|",
           *map(fmt,out),fmt(dict(means,kind="Mean")),"",
           "All columns count sender plus receiver in fractional tokens using log₂ 55,622 = 15.76 bits per ordinary shared symbol. These are information lengths, before literal safety text, setup or service costs. No observation here is a universal floor.","",
           "¹ Conditional subproblem. Hold the meaning pattern and the receiver’s context fixed, and vary each marked digit independently over ten values. Every resulting number is required, including leading zeros. Each assignment has a distinct meaning and one independent wording bit toggles the neutral prefix ‘Update.’. For n digits this gives 10ⁿ outcomes and twice as many exact strings. On this uniform subsource prefix coding requires at least n log₂10 bits for meaning, one more for wording, per boundary. For a worst-case fixed-length code round up each side separately. The count is a lower bound only if all those alternatives must remain distinguishable. A message already determined by context can need zero.","",
           "² Blind gpt-6.3-astra low continuations, then a normalized next-byte guessing game. The model sees only the prior and message kind. At byte t the program uses that forecast, prior and the true prefix through t−1. Start at 1/257 including end. In each suffix context from length 0 to 8, replace p with (observations of the next byte + 2p)/(context count + 2). Sum negative log₂ probability, including end. This is a proper predictive code with no zero probabilities. It is not a hidden model log probability. Mean cross-entropy bounds entropy from above in expectation for the specified source. One empirical cross-entropy is an estimate, not a sample-wise bound. The meaning description is a canonical sufficient set of facts for this pilot. Neither string equality nor entropy alone proves correct action.","",
           f"The resulting means in bits per side are {means['raw_bits']:.1f} exact and {means['key_bits']:.1f} semantic. Without the model guesses they are {means['raw_naive']:.1f} and {means['key_naive']:.1f}. This pilot is deliberately small. Do not transfer its numerical bounds to unrelated open text.",
           "","[Inputs and measurements](measurements.json) · [Computation](../../r11_floor.py)"]
    (p/"FLOOR.md").write_text("\n".join(lines)+"\n",encoding="utf8",newline="\n")
    print("\n".join(lines[:17]))
