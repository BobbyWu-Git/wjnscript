"""Independent design elicitation. No project files, specimens, past results or other proposals in prompts."""
from r5_cases import *
IDEAS=["coding theory","poker","medical diagnosis","simultaneous interpreting","chess opening books",
       "DNA compression","court precedent","stage improvisation","search engines","teaching"]
def idea(n,guard):
    p=ROOT/"ideas"/f"{n+1:02}.json"
    if p.exists():return
    msg=f"""Use a principle from {IDEAS[n]} as a high-level analogy for a text engineering problem. No domain advice or domain procedures. Given a 40k-token fictional tool history, preserve 20 decisions including joins, unstated information and next actions in under one fifth of delivered tokens. Must keep cautions and permissions in full and keep the original readable. Invent ONE specific mechanism different from common baselines: keyword or stem search, top passages, summary, compressing language, pictures, latest state, advance answers, reader feedback, paged queries, command boundaries, row templates, numeric outliers, diffs, identifier links, word coverage, compression surprise. Prefer offline, deterministic Python. What is the cheapest falsifiable test that could kill your proposal? No tools. Reply in under 105 words, in English, with only the idea and test."""
    guard("idea-"+str(n+1))
    a,u=ask("gpt-6.3-astra",msg)
    put(p,encode(dict(field=IDEAS[n],answer=a,usage=u,digest=sha(msg))))
