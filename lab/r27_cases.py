from r27_plan import *
from run12 import group,local,meter
# New subjects for each independent wave. Never use evaluation texts as vocabulary sources.
subjects=[
'miniature train scenery|print room scheduling|podcast editing|furniture catalog layout|orchestra staging|origami diagrams|terrarium exhibition|calendar app layout',
'watercolor workshop|toy camera testing|historical map legend|planetarium rehearsals|dance costumes|product photography|cafe menu proofreading|board game app scoring',
'bookbinding|bird guide plates|garden tour signage|game dialogue editing|music library shelving|quilt design|model harbor layout|animation timing software',
'paper airplane contest|drum tuition|community chess tournament|printmaking exhibition|tile mural|telescope demonstration|comic book lettering|illustration editor',
'fairground diorama|floral design|puppet repair|woodblock printing|museum lighting|yarn color sampling|school art show|subtitling editor',
'paper cutouts|comic strip translation|theatrical props|calendar illustration|circus lighting|art history slides|community choir|stargazing planner software',
'model windmill|rubber stamp design|amateur radio exhibit|fountain pen comparisons|puppet stage painting|folk dance rehearsal|knitting pattern proofs|photo gallery editor',
'origami competition|chamber music practice|poster color correction|stage set drawing|model trees|clay sculpture|ceramic model making|timetable editor']
def assignment(stage):
    i=int(stage[1:])-27
    return subjects[i%len(subjects)].split('|')
def task12(stage,conv,alternate=0):
    types=order(stage)[conv]
    what=assignment(stage)[conv] if not alternate else ['paper sculpture','nature calendar','audio drama','illustrated cookbook','percussion rehearsal','quilt exhibition','map legend design','drawing app'][conv]
    return f"""Fresh fictional dialogue. No tools, apps, files, web or outside actions. Ignore earlier examples. Work only with invented details. Write a realistic evolving exchange between two assistants working on {what}. They already share a goal and a short tentative plan. No names of people, places or companies, no real projects or person data. Do not use a rigid template for the actual messages. Write normal short complete English, about 12-26 words per message with specific facts, occasional numbers, decisions and dependencies. Vary the phrasing and keep references. A code edit can be a one-line formula or setting. The sender alternates each line. Each message must have useful information beyond the shared plan.
First line PRIOR plus the shared goal and plan, under 30 words. Then exactly {len(types)} numbered lines. On each give three parts separated with vertical bars:
1. ordinary message | same facts as short unordered notes without complete sentences | protected text
The first two parts must contain exactly the same facts, quantities, names, units, owners and commitments in different wording. The second part feeds a separate writer who sees facts only. Each part must stand without the other. Use the third part ONLY for any warning, ban, permission, approval dependency, uncertainty or doubt. Express these as a complete sentence there, never duplicate them in the first two parts. Use such a sentence on about one line in four, otherwise use a single dash for the third part. No extra output.
Message kinds in order:
"""+'\n'.join(f'{i+1} {k}' for i,k in enumerate(types))
def parse12(stage,i,f,alt=0):
    q=task12(stage,i,alt);assert f['prompt']==sha(q)
    if 'error' in f:raise ValueError('no receipt')
    s=f['answer'];s=s[-1] if isinstance(s,list) else s
    lines=[l.strip() for l in s.splitlines() if l.strip()]
    if len(lines)!=SIZES[i]+1 or not lines[0].startswith('PRIOR'):raise ValueError('length '+str(len(lines)))
    res=[]
    for k,(v,t) in enumerate(zip(lines[1:],order(stage)[i]),1):
        prefix=re.match(rf'^{k}[.):]?\s+',v)
        if not prefix:raise ValueError('label '+str(k))
        rawrow=re.split(r'(?<!\|)\|(?!\|)',v[prefix.end():].strip())
        if len(rawrow)!=3:raise ValueError('fields '+str(k))
        x,y,z=map(str.strip,rawrow)
        if not x or not y:raise ValueError('empty entry')
        if z in ('-','—','–',''):z=''
        # Unmarked possible notices remain in full, never silently excluded.
        if split(x)[1] or split(y)[1]:
            z=(x+' '+z).strip();x=y='.'
        res.append(dict(conv=i,turn=k,kind=t,prose=x,facts=y,notice=z,reference=((x if x!='.' else '')+' '+z).strip()))
    return dict(source=sha(q),prior=lines[0][5:].strip(' :'),messages=res)
def invent(stage,limit=71,final=False):
    p=D/stage;assert (p/'manifest.json').exists()
    todo=[];files=[]
    for i in range(8):
        out=p/'authors'/f'{i}.json'
        todo.append(dict(id='case'+str(i),role='author',prompt=task12(stage,i),out=out))
    if final:
        from guard11 import batch
        def one(i):
            t=todo[i]
            if t['out'].exists():return
            try:local(stage,t['id'],t['out'],t['prompt'],limit)
            except (PermissionError,ConnectionError) as e:write(t['out'],dict(error=type(e).__name__,prompt=sha(t['prompt'])))
        batch(one,[(i,) for i in range(8)],2)
    else:group(stage,'independent authors',todo,limit)
    missed=[]
    for i,t in enumerate(todo):
        try:files.append(parse12(stage,i,get(t['out'])))
        except ValueError as e:missed.append((i,str(e)));files.append(None)
    print('author issues',missed,flush=True)
    if missed:
        # Preserve missing efforts. Commission a different subject for the missing length before any arm can start.
        for i,why in missed:
            out=p/'authors'/f'{i}-other.json';q=task12(stage,i,1)
            try:local(stage,'other subject '+str(i),out,q,limit)
            except (PermissionError,ConnectionError) as e:write(out,dict(error=type(e).__name__,prompt=sha(q)))
            try:files[i]=parse12(stage,i,get(out),1)
            except ValueError:pass
    if None in files:raise ValueError('incomplete set, hold')
    write(p/'ordinary.json',files)
    ms=[m for j in files for m in j['messages']]
    assert Counter(m['kind'] for m in ms)=={k:8 for k in TYPES}
    print(stage,len(ms),'gate-only',sum(m['prose']=='.' for m in ms),'protected',sum(bool(m['notice']) for m in ms),'fact mismatch',sum(number(m['prose'])!=number(m['facts']) for m in ms))
if __name__=='__main__':invent(sys.argv[1],int(sys.argv[2]),'final' in sys.argv)
