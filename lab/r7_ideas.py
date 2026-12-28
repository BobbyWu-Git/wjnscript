from r5_ideas import IDEAS
from r5_cases import ask,put,sha,encode,Path
def suggest(i,guard):
    p=Path(f"round7/ideas/{i:02}.json")
    if p.exists():return
    prompt=f"""Use {IDEAS[i-1]} only as a high-level analogy. No domain instructions or advice. Give one surprising technique for reducing the total words AI assistants write and reread to coordinate a job. It should work as plain readable instructions without a glossary, installed code or training. Go beyond terseness, only reporting changes, shared pointers and asking for fixed fields. Preserve every warning, permission, uncertainty and human-facing answer in full. One example and one failure test. No tools. Under 90 words."""
    guard(p.name)
    a,u=ask("gpt-6.2-sol",prompt)
    put(p,encode(dict(field=IDEAS[i-1],digest=sha(prompt),answer=a,usage=u)))
