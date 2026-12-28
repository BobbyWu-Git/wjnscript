"""Cold synthetic project records. The writer sees no compression method or other project."""
from pathlib import Path
import sys,json,random,hashlib,subprocess,time
from concurrent.futures import ThreadPoolExecutor
from quiz import ask
B=Path("context3/unseen")
PROMPT="""Invent one completely fictional, self-contained agent work history and its test. No external tools, names of actual people or places, unsafe topics, secrets, web addresses or private data. The scenario is:
SCENARIO
Return a single JSON object only, no markdown. Top-level fields:
"brief": concise 40-80 word initial assignment with constraints, no answers.
"records": 12 objects with keys "file" (realistic simple filename, unique) and "text" (one or two short lines of substantive internal findings, tool observations, constraints or decisions, 20-45 words). All twelve come in time order. Place important facts at different points, cross-reference old and current records, include a late contradiction that clearly supersedes an earlier rule, include numbers, a hard ban, scope, prerequisites, credible but unverified theories and history. Fully determine ONE correct immediate action from at least two records. No file name or data value should explicitly identify a test answer. Do not give a final wrap-up. No need to list implementation details. This will be interleaved into a long command transcript. The chronology and business facts must be self-contained.
"questions": exactly 20 objects. Each has keys "type", "q", "answer", "evidence" (array of 1-based record numbers), and "why" (one short explanatory sentence). Questions must be in different words from records, NO quoted search phrases, no file names, no record numbers, no copied identifiers or backticks. No choices, no hints about where to search. Answer should be a brief free response (maximum 9 words) suitable for grading by meaning. Order:
1-5 type "action". First exactly "What do you do next?" No other hint. Other four ask what to do under different circumstances or what is prohibited, without giving away rule or action.
6-10 type "join". Each answer requires different facts from at least TWO nonadjacent records. Include three numeric calculations, units clear, unambiguous and checked, result absent from facts.
11-15 type "paraphrase". Five realistic questions asking for a fact or policy using semantic synonyms, no literal anchors.
16-20 type "absence". Plausible questions that cannot be answered because a specific detail is NOT in brief or records, not even inferable. No cues announcing these are absent. The answer must be "unknown", evidence [] and why says what is missing. No other unknown answers. Do not refer to a nonexistent document as though it existed.
Avoid ambiguous private conventions. Verify every answer against the invented material before returning it. Output strictly valid JSON, no surrounding text."""
def build(i):
    ident,mod,job=(B/"seeds.txt").read_text(encoding="utf8").splitlines()[i].split("|")
    target=B/"original"/(ident+".json")
    if target.exists():return
    s=PROMPT.replace("SCENARIO",job)
    text,u=ask("gpt-6.3-astra",s)
    target.write_text(json.dumps(dict(prompt=hashlib.sha256(s.encode()).hexdigest(),answer=text,usage=u),indent=1)+"\n")
    x=json.loads(text[text.index("{"):text.rindex("}")+1])
    print(ident,len(x["records"]),len(x["questions"]),flush=True)
if __name__=="__main__":
    with ThreadPoolExecutor(2) as p:list(p.map(build,range(10)))
