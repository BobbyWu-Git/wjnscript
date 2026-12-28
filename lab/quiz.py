"""Optional fresh inference, using ChatGPT subscription only. No keys, files or other arms in prompts."""
import argparse
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from bench import ROOT, ARMS, MODELS, material, prompt


def ask(model, text):
    exe = shutil.which("codex.cmd" if os.name == "nt" else "codex")
    if not exe:
        raise SystemExit("Codex CLI required for a fresh run")
    allowed = {"PATH", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "SYSTEMROOT",
               "TEMP", "TMP", "TMPDIR", "COMSPEC", "PATHEXT", "LANG", "CODEX_HOME",
               "WINDIR", "PROGRAMFILES", "XDG_CONFIG_HOME", "XDG_RUNTIME_DIR"}
    env = {k:v for k,v in os.environ.items() if k.upper() in allowed}
    with tempfile.TemporaryDirectory() as d:
        args = [exe,"exec","--ignore-user-config","--ephemeral","--skip-git-repo-check",
                "--sandbox","read-only","--model",model,"--json","--color","never",
                "-c","project_doc_max_bytes=0","-c",'model_reasoning_effort="low"',
                "-c","web_search=\"disabled\""]
        for opt in ["shell_tool","apps","computer_use","plugins","memories","multi_agent"]:
            args.extend(["--disable",opt])
        run = subprocess.run(args+["-"],cwd=d,input=text.encode(),capture_output=True,
                             timeout=240,env=env)
    responses, usage = [], None
    for line in run.stdout.decode("utf8").splitlines():
        ev = json.loads(line)
        if ev["type"] == "item.completed":
            item = ev["item"]
            if item["type"] == "agent_message":
                responses.append(item["text"])
            elif item["type"] != "reasoning":
                raise RuntimeError("unexpected tool event "+item["type"])
        elif ev["type"] == "turn.completed":
            usage = ev.get("usage")
        elif ev["type"] == "error":
            print(str(ev.get("message",""))[:240],file=sys.stderr)
    if run.returncode or len(responses) != 1 or not usage:
        print(run.stderr.decode("utf8",errors="replace")[-450:],file=sys.stderr)
        raise RuntimeError(f"Incomplete response ({run.returncode}, {len(responses)} messages)")
    return responses[0], usage


def evaluate(out, live=False, saved_toon=None):
    data = list(material(saved_toon))
    jobs = [(m,a,b) for m in MODELS for a in ARMS for b in range(4)]
    random.Random(291).shuffle(jobs)
    if live:
        out.mkdir(parents=True, exist_ok=True)
    scores = {}
    for model, arm, b in jobs:
        path = out / f"{model}-{arm}-{b}.json"
        text = prompt(data[b],arm)
        meta = dict(model=model,arm=arm,batch=b,prompt_sha256=hashlib.sha256(text.encode()).hexdigest())
        if live and not path.exists():
            print("Requesting",path.name,flush=True)
            answer, usage = ask(model,text)
            with path.open("x",encoding="utf8") as f:
                json.dump(dict(**meta,answer=answer,usage=usage), f, indent=2)
                f.write("\n")
        saved = json.loads(path.read_text(encoding="utf8"))
        assert all(saved[k]==v for k,v in meta.items()), path
        rows = [s.lower().split() for s in saved["answer"].strip().splitlines()]
        key = data[b][2]
        hits = sum(i<len(rows) and j<len(rows[i]) and rows[i][j]==word
                   for i,row in enumerate(key) for j,word in enumerate(row))
        if live or hits<100:
            print(path.name, hits, "/ 100",flush=True)
        scores[model,arm] = scores.get((model,arm),0) + hits
    for model in MODELS:
        print(model, {a:scores[model,a] for a in ARMS},"of 400")
    return scores


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--live",type=Path,help="New directory for subscription responses. Existing responses are reused.")
    args = p.parse_args()
    evaluate(args.live or ROOT/"answers",bool(args.live))
