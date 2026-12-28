"""Offline round-three replay. Standard library. Run from the checkout root."""
import sys,json,statistics,hashlib,time
from pathlib import Path
from context_read import D,MODELS,body,task,raw,questions,score,digest
from context_bench import evidence
from context_grade import score_case,B,REPLIES
from context_stress import history,get,questions as unseen_questions
from wjnfold import fold,unfold,preview

ARMS="full fold caveman toon plain recent view plain-find same second".split()
def check(recount=False):
    if not __debug__:raise SystemExit("Use Python without -O")
    benchmark=json.loads((D/"comparison.json").read_text())
    frozen=json.loads((D/"manifest.json").read_text())
    screen=json.loads((D/"screen.json").read_text())
    for i in range(1,11):
        data=raw(i)
        assert digest(data)==frozen[i-1]["sha256"]
        assert digest(json.dumps(questions(i),sort_keys=True))==frozen[i-1]["key_sha256"]
        payload=fold(data.encode())
        assert unfold(payload)==data.encode()
        assert preview(data.encode())==body(i,"view")
        assert body(i,"view")+evidence(i,data)==body(i,"fold")
        assert len(payload)==screen[i-1]["store"]
        test=history(i).encode()
        assert unfold(fold(test))==test
    print("20/20 exact byte round trips. Main study, 200 decisions per reader.")
    print("Format           o200k   cl100k     Qwen DeepSeek    Sol  Astra Haiku")
    for arm in ARMS:
        rows=benchmark[arm]
        for r in rows:
            i=r["case"];s=body(i,arm)
            assert digest(s)==r["digest"]
            if recount:
                from counters import counts
                assert list(counts(s))==r["context"]
                assert list(counts(task(i,arm)))==r["input"]
            for m,expected in r["scores"].items():
                assert expected==score(m,i,arm)
        total=list(map(sum,zip(*(r["context"] for r in rows))))
        votes=[str(sum(r["scores"][m]["hits"] for r in rows)) if all(m in r["scores"] for r in rows) else "-" for m in MODELS]
        print(f"{arm:14}"+''.join(f"{v:9}" for v in total)+" "+''.join(f"{v:>6}" for v in votes))
    print("Unseen histories. All-in prompt and answer costs, including evidence requests.")
    held=json.loads((B/"results.json").read_text())
    for i in range(1,11):
        verdict=score_case(i)
        for m,kind in REPLIES:
            assert held[m]["rows"][i-1][kind]==verdict[m+"-"+kind]
    if recount:
        from context_stress_stats import build
        assert held==json.loads(json.dumps(build()))
    for m in MODELS:
        z=held[m]["summary"]
        n=[sum(z["correct"][k].values()) for k in ("full","fold")]
        print(m,"full",n[0],"folded",n[1],"lookups",z["lookups"],"o200k",z["full_tokens"][0],"->",z["compact_tokens"][0],"median seconds",z["medians"]["full_seconds"],"->",z["medians"]["fold_seconds"])
    from context_prose_grade import evaluate
    print("Post-hoc notes, Sol/Astra", [sum(sum(evaluate(i)[j]) for i in range(1,11)) for j in range(2)])
    print("Numeric or semantic agreement on the original tasks does not guarantee reliable retrieval on new tasks.")
if __name__=="__main__":check("--count" in sys.argv)
