"""Fictional data only. Each writer is a fresh, isolated subscription turn."""
import json,hashlib,sys,re,random
from pathlib import Path
from quiz import ask
ROOT=Path("round4")
def sha(s):return hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()
def check_freeze():
    lock=(ROOT/"FREEZE.md").read_text()
    for p in ("wjnfold.py","wjnnotes.py"):
        if sha(Path(p).read_text(encoding="utf8")) not in lock:raise RuntimeError("frozen filter changed")
def seeds():return (ROOT/"topics.txt").read_text(encoding="utf8").strip().splitlines()
INSTRUCTION="""Write original evaluation material for a fictional work assistant. Only this message supplies context. No tools. No references to real people, companies, websites, credentials or private information. Return only valid JSON, with the requested fields.

ASSIGNMENT

Construct a natural working history of a single job in progress. Invent all of the details. Vary the native format of successive artifacts as this job warrants. Include credible command outputs, tables or machine records, intermediate working notes, and decisions. Give concrete units, a conditional rule, credible but unverified information, a hard prohibition and an unambiguous late revision. The next step must follow from two separated pieces of evidence. Never mark which facts will be queried. Do not put quiz answers in an ending recap.

Return a JSON object with these fields:
"brief": self-contained assignment in 40-80 words.
"steps": 12 chronological objects, each with "command" (a plausible inspection command, plain text), "output" (actual job evidence in the form this command would naturally return) and "note" (brief operator observation or empty). Each step should carry distinct facts. No command will be executed.
"archive": 4 different domain-appropriate tool reports of unrelated historical material from closed cases, interleaved with the current work. Each has "command" and "row", a repeatable detailed line template about separate past cases using tokens {id} for row id, {n} and {m} for measurements, {date} for date, {group} for a categorical code. Include enough context for each row to read naturally. Do not rely on these past cases to answer any question.
"questions": exactly 20 objects with "kind" (one of action, join, paraphrase, absence), "q", "answer" (concise reference answer), "why" (one sentence derivation), "steps" (array of 1-based evidence indices).
Five action questions, first exactly "What do you do next?" with no hints. The other four ask for an action under differing circumstances. Five join questions, each combining at least two nonadjacent artifacts, including three calculations checked for consistency. Five paraphrases requiring semantic understanding. Five plausible questions about genuinely unavailable details whose answer is "unknown", with empty steps and rationale explaining the gap. No prompts announcing which details are missing. No other unknown answers. All questions free response, no choices, no quoted strings, literal lookup cues, filenames, record indices, references to steps or hints. Use different words from the history and include no answers in the questions. Make the complete key fair and unambiguous. Do not provide any extra text."""
def read(i):
    data=json.loads((ROOT/"writer"/f"{i:02}.json").read_text())
    text=data["answer"]
    return json.loads(text[text.index("{"):text.rindex("}")+1])
def create(i):
    check_freeze()
    p=ROOT/"writer"/f"{i:02}.json"
    if p.exists():return
    msg=INSTRUCTION.replace("ASSIGNMENT",seeds()[i-1].split("|",1)[1])
    text,u=ask("gpt-6.3-astra",msg)
    with p.open("x",encoding="utf8") as f:json.dump(dict(digest=sha(msg),answer=text,usage=u),f,indent=1)
    d=read(i)
    print(i,len(d["steps"]),len(d["archive"]),len(d["questions"]),flush=True)
if __name__=="__main__":
    for i in range(1,11):create(i)
