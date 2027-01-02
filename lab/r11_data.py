"""Synthetic open-language messages. Only the project theme and the order of speech acts are controlled."""
from r11_floor import *
from r8_data import write,get,sha
import itertools
SIZES=(2,10,10,10,2,2,10,50)
TRADES=[
"ceramic glazes","live theatre lighting","board game editing","bicycle assembly","paper conservation","orchard planning","music festival logistics","wildlife camera software",
"telescope scheduling","garden irrigation","musical instrument repair","museum imaging","map printing","clay sculpture","textile dyeing","game engine development",
"chocolate packaging","botanical illustration","model railroad electronics","canoe rentals","comics lettering","ceramic tile sorting","film continuity","ocean wave simulation",
"figure skating schedules","adventure novel editing","planetarium shows","furniture fitting","art cataloging","orchid growing","sound mixing","library search software",
"bird migration study","handmade paper","bicycle wheelbuilding","pottery classes","clock restoration","hiking trail signage","choir rehearsals","color calibration tools",
"desk lamp assembly","basket weaving","puppet production","diorama painting","book restoration","cider pressing","glider modeling","garden layout software",
"calligraphy supplies","student newspaper","maker workshop","theatre props","telescope fabrication","comedy festival","aquarium displays","astronomy data pipelines",
"ceramic glaze mixing","model airfield layout","crossword editing","museum storage","fabric finishing","tour scheduling","storyboard editing","fabric pattern software"]
def topics(stage):
    n=0 if stage=="practice" else int(stage[1:])-10
    return [TRADES[(8*n+i)%len(TRADES)] for i in range(8)]
def order(stage):
    g=random.Random(61123 if stage=="practice" else 81073+int(stage[1:]))
    a=[]
    while len(a)<sum(SIZES):
        row=list(TYPES);g.shuffle(row);a+=row
    it=iter(a)
    return [list(itertools.islice(it,n)) for n in SIZES]
def task(stage,i):
    kinds=order(stage)[i]
    return f"""Independent creative writing exercise. Ignore earlier conversations. No tools, apps, web, repository, external actions or helpers.
Invent a realistic ongoing exchange between two working agents in the field of {topics(stage)[i]}. Write exactly {len(kinds)} messages of natural English, in order. Both desks know the public project premise. They exchange new observations, ideas and actions. Realistic trade language. Give the project concrete invented artifacts and labels, no people's names, company names, locations, contact details or secrets. Stay on one coherent problem. Vary the shape and length of each message, roughly 30 to 65 words. No template or headings. At least one fresh number or short numeric identifier in every message, with an unambiguous role. Include multiple substantive facts per message, who should do the next thing or why a decision is still open. Introduce reversals and references back where natural. Use a small literal code edit, formula, or equipment configuration for code changes. A history summary must actually integrate prior developments or the project's long backstory.
When there is a warning, prohibition, permission, doubt or uncertainty, put it in a complete standalone sentence and mark that sentence by enclosing it in double braces like {{{{Do not send the draft.}}}} Include such sentences where appropriate in roughly one message in three. The marks are only for the operator service. Do not use them for routine facts. Use only invented details. No real harm, client activity, pricing, credentials or medical advice.
Line one is the short public premise beginning with the word PRIOR. Each subsequent line is a single message beginning with its number then a space. No other output. Do not include the speech act labels.
Required speech acts by line:
"""+"\n".join(f"{j+1} {k}" for j,k in enumerate(kinds))
def root(stage):return ROOT/stage
def read_source(stage,i):
    r=get(root(stage)/'authors'/f'{i}.json')
    assert r['prompt']==sha(task(stage,i))
    raw=r['answer'].strip().splitlines()
    lines=[s.strip() for s in raw if s.strip()]
    assert lines[0].startswith("PRIOR"),(stage,i,'prior')
    prior=lines[0][5:].lstrip(": ")
    rows=[]
    for j,(s,k) in enumerate(zip(lines[1:],order(stage)[i]),1):
        m=re.fullmatch(r'(\d+)[.):]?\s+(.+)',s)
        assert m and int(m[1])==j,(stage,i,j,s[:24])
        rows.append(dict(num=j,kind=k,text=m[2]))
    assert len(rows)==SIZES[i]==len(lines)-1,(stage,i,len(rows),len(lines)-1)
    return dict(trade=topics(stage)[i],prior=prior,messages=rows)
def setof(stage):return [read_source(stage,i) for i in range(8)]
