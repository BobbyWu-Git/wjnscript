"""Evidence ledger for logs. Omit routine runs by exception, with no fixed output budget."""
import argparse
from collections import Counter
from pathlib import Path
import re
import sys
from wjnfocus import COMMAND, PROTECT, shape

# Keep values that can reverse a decision even inside a high-volume record family.
EXCEPTION = re.compile(
    r"\b(?:except\w*|overrid\w*|unresolved|unknown|changed|revis\w*|"
    r"refused|veto\w*|supersed\w*|reject\w*|withdraw\w*|"
    r"stop|unsafe|uncertain|don't|defer\w*|concern|shouldn't|needs? review|"
    r"unconfirmed|risky|unverified|revok\w*|not allowed|waiv\w*|"
    r"bypass\w*|danger\w*|invalid\w*|forbidden|keep clear|unapproved|"
    r"banned|reserved for|caveat|do nothing|ought not|beware)\b",re.I)

def render(text):
    lines=text.splitlines()
    mark=[bool(PROTECT.search(s) or EXCEPTION.search(s)) for s in lines]
    for j,s in enumerate(lines[1:],1):
        if mark[j-1] and s.strip() and (s[0].isspace() or lines[j-1].rstrip().endswith(":")):
            mark[j]=True
    starts=sorted({0,len(lines)}|{i for i,s in enumerate(lines) if COMMAND.match(s)})
    omitted=set()
    for a,b in zip(starts,starts[1:]):
        if b-a<24:continue
        # A group is disposable only where most nearby rows follow recurring
        # layouts. Do not use similarity to a query as a reason to discard.
        forms=[shape(l) for l in lines[a:b]]
        freq=Counter(forms)
        repeated=[freq[k]>=7 for k in forms]
        for offset,k in enumerate(forms):
            j=a+offset
            if offset<2 or mark[j] or not repeated[offset] or not lines[j].strip():continue
            window=repeated[max(0,offset-6):offset+7]
            if sum(window)*2>=len(window):
                omitted.add(j)
    if not omitted:return "Complete text. Line endings normalized.\n"+text
    out=[f"SHORTENED. Omitted {len(omitted)} of {len(lines)} lines in repetitive runs. "
         "Numbers and IDs can vary there. L ranges identify retained lines in the original. "
         "Check it before relying on omissions."]
    start=None
    for j in range(len(lines)+1):
        if j==len(lines) or j in omitted:
            if start is not None:
                out.append(f"[L{start+1}-{j}]")
                out.extend(lines[start:j])
                start=None
        elif start is None:start=j
    return "\n".join(out)+"\n"

def cli(argv):
    ap=argparse.ArgumentParser(prog="wjnscript ledger",description=__doc__)
    ap.add_argument("file",type=Path)
    p=ap.parse_args(argv).file
    try:
        result=render(p.read_bytes().decode("utf8"))
        sys.stdout.buffer.write(("Full text: "+str(p)+"\n"+result).encode())
    except (ValueError,OSError) as exc:
        print("error:",exc,file=sys.stderr)
        return 1
    return 0
if __name__=="__main__":sys.exit(cli(sys.argv[1:]))
