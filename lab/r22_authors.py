"""Short ordinary exchanges with no book examples. Practice, not held-out evidence."""
from r21_open import *
from cloud11 import cloud
from guard11 import guard
O=root('r22')
themes=['two agents testing and improving the display of a fictional calendar app, one designing and one checking',
        'two agents maintaining a fictional photo album app, one fixing layout problems and one reviewing test results',
        'two agents planning the samples and print proofs of a fictional local art exhibition',
        'two agents rehearsing and adjusting the sound and lighting cues for a fictional puppet play','two agents proofreading and revising a fictional tabletop puzzle booklet']
def make(live=False):
    todo=[]
    for i,topic in enumerate(themes):
        text=f"""Fictional writing only. No tools, files, web or external actions. Write a realistic short exchange between {topic}. Give them ten consecutive lines alternating speakers as the work evolves. Focus on everyday messages that working agents send one another. Each line one to three complete natural sentences, 15 to 32 words. At least two details per line. Include observations, next steps, surprises, revisions and questions. Some numbers, no personal data, no actual users, no companies, no secret or business data. Never use a fixed sentence pattern. Around two or three lines should contain a warning, prohibition, permission, approval dependency or uncertainty. Enclose any such clause in a standalone full sentence marked by double braces, for example {{{{Do not move this yet.}}}}. Begin with a one-sentence shared project premise on its own line starting with PRIOR. Then ten lines starting with 1. through 10. No other output, no speaker labels."""
        todo.append(dict(id='desk'+str(i),prompt=text,out=O/'authors'/f'{i}.json'))
    if live:
        for q in (todo[2:],):
            guard('practice22 authors')
            try:cloud(q,'practice22',group='own')
            except RuntimeError as e:print('Author group incomplete',e)
    jobs=[]
    for i,t in enumerate(todo):
        if not t['out'].exists():continue
        z=get(t["out"]);assert z["prompt"]==sha(t["prompt"])
        lines=[x.strip() for x in z['answer'].strip().splitlines() if x.strip()]
        assert len(lines)==11 and lines[0].startswith("PRIOR")
        m=[]
        for k,l in enumerate(lines[1:],1):
            hit=re.fullmatch(fr"{k}[.)]?\s+(.+)",l)
            assert hit and l.count("{{")==l.count("}}")
            m.append(dict(num=k,text=hit[1]))
        jobs.append(dict(prior=lines[0][5:].strip(' :'),messages=m))
    write(O/'practice.json',jobs)
    print([(j["prior"],sum(bool(literal(m)) for m in j['messages'])) for j in jobs])
if __name__=="__main__":make("live" in sys.argv)
