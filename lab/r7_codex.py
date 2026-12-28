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



def askjob(model, text):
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
    if run.returncode or not responses or not usage:
        print(run.stderr.decode("utf8",errors="replace")[-450:],file=sys.stderr)
        raise RuntimeError(f"Incomplete response ({run.returncode}, {len(responses)} messages)")
    return responses[-1], usage, responses[:-1]
