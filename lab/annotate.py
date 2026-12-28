"""Turn each invented source into one aligned bilingual clause inventory, without the key."""
import sys,hashlib,json
from concurrent.futures import ThreadPoolExecutor
from synthesize import B,source
from quiz import ask

PROMPT="""Translate five synthetic handovers into compact aligned mathematical records. Preserve ALL facts including reasons, history, uncertainties, sources, precision, owners, exceptions, numbers and units. Do NOT solve or add deductions. No tools. Each record starts with its 2 digit ID alone. Then 12 to 22 lines each exactly TAG|ASCII phrase|Chinese phrase. No blank lines, fences, headers or commentary. Same information both sides. Extremely short telegraph math, remove function words, use relations instead of sentences. Chinese ordinary vocabulary must be simplified Chinese, terse classical when shorter. Keep proper names (including named sources), code, units, literal quotes, numbers and times EXACTLY. English side printable ASCII only. Use Arabic digits. Never refer to an earlier or later line by position: lines will be sorted. Use one fact per line, combine related values in a single line if shorter. No ; or | inside either phrase. Tags (one capital letter) are mandatory:
G goal, F fact, D done, B blocker, N negated fact, U unknown, M mandatory, X prohibited, T next, R tentative/risk, A request, S sourced evidence, C condition implies effect, O ordered sequence, L limit, K cause and effect.
For C and K separate antecedent from consequence with =>, for O use > between consecutive steps, for S use : between source and statement. Separators required in BOTH corresponding phrases. Use & for conjunction, / for alternatives, = <= >= where applicable, braces for literal sets. Include explicit dependencies. No implicit time order outside O. Example:
01
G|match wax|配蜡
S|report:lime=3kg|报告:石灰=3kg
C|lime<5kg=>wait|石灰<5kg=>等
X|heat wax|加热蜡
O|mix>test>cut|混>试>切
Inputs:
"""
def annotate(n):
    p=B/f"pairs{n}.txt"
    if p.exists(): return
    msg=PROMPT+"\n".join(h[:2]+" "+note for h,note,*_ in source(n))
    reply,u=ask("gpt-6.3-astra",msg)
    p.write_text(reply.strip()+"\n",encoding="utf8")
    (B/f"pairs{n}.receipt").write_text(json.dumps({"model":"gpt-6.3-astra","prompt_sha256":hashlib.sha256(msg.encode()).hexdigest(),"usage":u}))
    print("annotated",n,flush=True)
if __name__=="__main__":
    with ThreadPoolExecutor(2) as pool:list(pool.map(annotate,range(6)))
