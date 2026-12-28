"""Frozen hand-written pilot. No project codec is used to generate the candidate."""
import json
import random
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = "goal item site target per max state done evidence unknown request".split()
QUESTIONS = ["Goal verb?", "What item (plural)?", "Which site?", "Target count?",
             "Per what unit?", "Maximum per unit?", "Current state?", "Count done?",
             "Evidence source?", "Unresolved topic?", "Requested verb?"]
LEGEND = "Fields: goal verb, item, site+target count, unit+max per unit, state+done count, evidence, unresolved topic, requested verb.\n"
ARMS = ("english", "json", "toon", "draft")
MODELS = ("gpt-6.2-sol", "gpt-6.3-astra")
INTRO = ("Answer only from the supplied records in order. No tools. For each record answer its ten questions in order. "
         "Use exact words or digits from that record. Return ten lines, each with ten space-separated answers. "
         "No numbering, punctuation, headers or explanations. Use ? for an unknown answer.\nRecords:\n")


def cases():
    data = []
    for line in (ROOT / "cases.txt").read_text(encoding="utf8").splitlines():
        kind, draft, note = line.split("|")
        # Check that every payload atom also occurs in the English.
        words = re.findall(r"[A-Za-z]+", note)
        numbers = list(map(int, re.findall(r"\d+", note)))
        verb, item, site, unit, state, evidence, unknown, request = re.findall("[A-Za-z]+", draft)
        assert all(w.lower() in [v.lower() for v in words] for w in (verb,item,site,unit,state,evidence,unknown,request))
        assert re.findall(r"\d+", draft) == [str(n) for n in numbers]
        target, cap, done = numbers
        assert 0 <= done <= target and cap > 0
        assert draft == f"{verb} {item} {site}{target} {unit}{cap} {state}{done} {evidence} {unknown} {request}"
        obj = dict(zip(FIELDS, [verb,item,site,target,unit,cap,state,done,evidence,unknown,request], strict=True))
        data.append((kind, draft, note, obj))
    assert len(data) == 40 and len(set(x[1] for x in data)) == 40
    assert sorted([sum(row[0] == k for row in data) for k in set(x[0] for x in data)]) == [8]*5
    return [data[i+8*k] for i in range(8) for k in range(5)]


def material(saved_toon=None):
    data = cases()
    batches = [data[i:i+10] for i in range(0,40,10)]
    tables = [[x[3] for x in batch] for batch in batches]
    js = """import {encode,decode} from '@toon-format/toon';
    import {readFileSync} from 'node:fs';
    import assert from 'node:assert/strict';
    const inputs=JSON.parse(readFileSync(0,'utf8'));
    console.log(JSON.stringify(inputs.map(obj=>{const t=encode(obj);assert.deepEqual(decode(t),obj);return t})))"""
    toon = saved_toon if saved_toon is not None else json.loads(subprocess.check_output(["node", "--input-type=module", "-e", js],
                                              input=json.dumps(tables).encode(),cwd=ROOT))
    rng = random.Random(46893)
    for b, group in enumerate(batches):
        questions, key = [], []
        for i, (_, _, _, obj) in enumerate(group):
            idx = rng.sample(range(11),10)
            questions.append(str(i+1)+". "+" ".join(QUESTIONS[j] for j in idx))
            key.append([str(obj[FIELDS[j]]).lower() for j in idx])
        records = dict(english="\n".join(x[2] for x in group),
                       json=json.dumps(tables[b],separators=(",",":")), toon=toon[b],
                       draft=LEGEND+"\n".join(x[1] for x in group))
        yield records, "\nQuestions by record:\n"+"\n".join(questions), key


def prompt(parts, arm):
    records, questions, _ = parts
    return INTRO + records[arm] + questions + "\n"


def study():
    import tiktoken
    batches = list(material())
    for name in ["o200k_base","cl100k_base"]:
        enc = tiktoken.get_encoding(name)
        def count(s):
            return len(enc.encode(s))
        def total(arm):
            return sum(count(r[arm]) for r,_,_ in batches)
        base = total("english")
        print(name)
        for arm in ARMS:
            n = total(arm)
            print(arm, n, f"{100*(1-n/base):.2f}%", "with quiz",sum(count(prompt(b,arm)) for b in batches))
        print("legend",count(LEGEND),"cost for 4",total("draft")-sum(count(r["draft"][len(LEGEND):]) for r,_,_ in batches))
        data = cases()
        def cost(i,n):
            return count((LEGEND if i==1 else "")+"\n".join(x[i] for x in data[:n]))
        print("one legend for 40",cost(1,40),"vs",cost(2,40))
        print("40 separate",sum(count(LEGEND+x[1]) for x in data),"vs",sum(count(x[2]) for x in data))
        for pct in (0,30):
            good = [n for n in range(1,41) if cost(1,n)*100 <= (100-pct)*cost(2,n)]
            print("first prefix reaching",pct,"%", min(good,default=None))
        print("raw without legend",sum(count(r["draft"][len(LEGEND):]) for r,_,_ in batches))
    print("40 records, 4 forms, 400 questions per form")


if __name__ == "__main__":
    study()
