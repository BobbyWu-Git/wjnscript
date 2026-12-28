"""Independent normal writing sample. No test questions, keys, length goal, or competitors."""
from acting import *
from render import write
from concurrent.futures import ThreadPoolExecutor
def normal(model):
    outputs=[]
    notes=[r for n in range(6) for r in source(n)]
    step=15
    for i in range(0,len(notes),step):
        prompt=("Write a normal working handover to another agent for each separate fictional assignment below. "
                "Use your usual natural style. Preserve the facts, evidence, uncertainties, instructions, numbers and constraints. "
                "No tools. Each handover should stand on its own. For machine collection start each with the original two-digit number followed by a space. "
                "No introduction, no markdown, one paragraph per assignment.\n"+"\n".join(r[0][:2]+" "+r[1] for r in notes[i:i+step]))
        receipt=B/f"ordinary-{model}-{i}.json"
        if not receipt.exists():
            a,u=haiku(prompt) if model=="Haiku" else ask(MODELS[model],prompt)
            with receipt.open("x",encoding="utf8") as f:json.dump(dict(answer=a,usage=u,prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest()),f,indent=2)
        data=json.loads(receipt.read_text())
        assert data["prompt_sha256"]==hashlib.sha256(prompt.encode()).hexdigest()
        texts=re.split(r"(?m)^\s*(\d\d)[.:\-]?\s+",data["answer"])[1:]
        assert [int(x) for x in texts[::2]]==list(range(i+1,i+step+1)),(model,i,texts[::2])
        outputs+=[" ".join(t.strip().splitlines()) for t in texts[1::2]]
        print(model,i,len(outputs),flush=True)
    write("normal"+model,outputs)
if __name__=="__main__":
    with ThreadPoolExecutor(3) as pool:list(pool.map(normal,MODELS))
