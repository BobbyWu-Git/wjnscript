"""Fresh synthetic text generation and independent English/Caveman comparisons."""
from pathlib import Path
import hashlib,json,re,sys
from concurrent.futures import ThreadPoolExecutor
from quiz import ask
B=Path("general")
SYN="""Create original fictional data for a communication benchmark. No tools. For each of five sketches write one rich English handover agent to agent. No personal information or real services. 155-190 words per case. Dense telegraphic English with short sentences, 15-22 materially distinct facts per case. Avoid filler. Include a goal, evidence sources named, observations with explicit certainty, constraints, real numbers with units, history, a disputed or unresolved issue, and conditional rules. Vary structure and order. Enough facts to reason, no contradictions except attributed disagreements. Specify a unique next action through the rules. Then write a blind decision quiz. Five short multiple choice probes in this exact order: next action, forbidden action, necessary prerequisite, remaining unknown, NEW numerical conclusion requiring at least two different facts (specify units, all options same unit, answer must not appear directly). Make alternatives plausible, similar lengths. Ensure one provably correct option, written FIRST before randomization. No yes/no or mere retrieval. Choices at most 7 words. No pipes inside fields.
Output exactly five blocks separated by a blank line, no markdown. Each block exactly seven lines:
two digit ID and type copied from before the pipe
one English paragraph on one line
next question?|correct|wrong|wrong
forbidden question?|correct|wrong|wrong
prerequisite question?|correct|wrong|wrong
unknown question?|correct|wrong|wrong
calculation question?|correct|wrong|wrong
Sketches:
"""
ENG="Use as few tokens as possible without losing a single fact. Excellent telegraphic English, self contained. Abbreviate where clear. Preserve every name, number, unit, condition, source, certainty and negation."
def source(n):
    return [x.splitlines() for x in (B/f"source{n}.txt").read_text(encoding="utf8").strip().split("\n\n")]
def generate(args):
    mode,n=args
    out=B/f"{mode}{n}.txt"
    if out.exists():return
    if mode=="source":
        text=SYN+"\n".join((B/"seeds.txt").read_text().splitlines()[5*n:5*n+5])
    else:
        rule=ENG
        if mode in ("ultra","wenyan-ultra"):
            raw=Path("scratch/SKILL.md").read_bytes()
            assert hashlib.sha256(raw).hexdigest()=="c056151d372213456186a6abbd20480215051888c97908e7f54046f59ad087e9"
            lang="classical Chinese" if mode.startswith("wenyan") else "English"
            rule=raw.decode()+"\n/caveman "+mode+"\nReply language: "+lang+". Follow this skill exactly for this in-chat reply."
        text=rule+"\nNo tools. Compress each of these five independent fictional agent handovers. Keep all facts. Return the five compressed replies only, one line each, start each with original two-digit ID and space. No headings or code fences.\n"+"\n".join(x[0][:2]+" "+x[1] for x in source(n))
    model="gpt-6.3-astra"
    reply,usage=ask(model,text)
    out.write_text(reply.strip()+"\n",encoding="utf8")
    (B/f"{mode}{n}.receipt").write_text(json.dumps(dict(model=model,prompt_sha256=hashlib.sha256(text.encode()).hexdigest(),usage=usage)))
    print("saved",mode,n,len(reply),flush=True)
if __name__=="__main__":
    jobs=[(m,n) for m in sys.argv[1:] for n in range(6)]
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(generate,jobs))
