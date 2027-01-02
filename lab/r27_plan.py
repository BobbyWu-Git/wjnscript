"""Only ordinary practice exchanges count. Frozen, balanced population, without per-cell revision."""
from r11_lang import *
from r11_race import PACT,REFLECT
from r8_report import save
from collections import Counter
import itertools,math,sys
D=Path('round12')
FAMS={
'thought':'Join related clauses as one compact thought. Prefix a clause with a role mark only if that role would otherwise be ambiguous. Let the arguments carry all observations.',
'number':'Use one decimal triple for a group of facts if it saves space. First digit 0 report 1 I did 2 I will 3 we did 4 we will 5 you did 6 please do 7 can you 8 did you 9 I propose. Second digit 0 literal 1 measured 2 changed 3 found 4 complete 5 fixed 6 pending 7 unchanged 8 need 9 question. Third 0 end 1 and 2 but 3 because 4 so 5 then 6 while 7 if 8 before 9 after. Follow with the payload. Ordinary quantities have units. Other text literal.',
'order':'Position carries subject then observation then next actor/action. A question mark makes the last argument a request. A shared subject stays silent inside a thought. Use a thin space or punctuation only where necessary.',
'state':'Compare each event to the public task, plan and all prior turns available to the other side. Write only the new information. Use explicit corrections instead of silently overwriting history. Never omit the occurrence of a planned event.',
'name':'Introduce economical private names within this conversation where later uses repay the first definition. Define each once inline as X=full name before any use. Reuse X. Drop names when a conversation ends. Pay the entire definition in the message.',
'voice':'Use terse international particles as grammatical endings after open payloads. た I finished, 次 I will, か I ask, 君 please do, 不 negate, 比 comparison, → result, 後 later. Bare statements are observations. Keep exact scope.',
'wire':'Prefer one or two contiguous compound signs, with decimal quantities kept as actual digits. Compress whole predicates, not isolated words. Put remaining literal arguments directly next to the signs. Use no other shorthand unless unmistakable.',
'echo':'First identify in your head what the receiving desk already expects from public information. Send the exceptions and any new observation, commitment, reason or question. An expectation is never a confirmed result.',
'quote':'Write economical verbatim pieces of the evidence only once. Bind a shared phrase to several predicates by adjacency. A literal phrase can stand alone. The receiving desk restores complete sentences.',
'cascade':'Group evidence by cause then change then consequence, with one shared subject. Omit stages that are absent. A change is old→new, a cause precedes ⇒, and a question or request ends the line.',
'merge':'Use the very shortest easily readable mixture of scripts, digits, ordinary words and signs. Two consecutive signs may convey one thought, but preserve every argument.',
'index':'Address a fact already shared by its position in the same conversation, with the new part beside it. Prefix ↩n only for a real backward pointer to turn n. Avoid pointing when a literal is shorter.'}
CORE="""One line per message. Open literal arguments can be in any language. Role signs at a clause start mean 已 I completed, 将 I will, 求 please do, ? I ask, = observed result, → therefore, 比 compare, 待 still pending, 反 I disagree, + additionally. Unmarked text is literal. Never code or suppress a warning, prohibition, permission, doubt or approval condition. Keep them verbatim. Never invent a fact.
"""
def material():
    # Only independently authored ordinary notes from earlier development, never the present wave.
    old=[m for j in setof('practice') for m in j['messages']]
    old+=get(root('r15')/'private.json')['messages']
    old+=[v for j in get(root('r22')/'practice.json') for v in j['messages']]
    old+=[dict(text=re.sub(r'^\d+[.)]?\s+','',v)) for v in get(root('practice50')/'author.json')['answer'].splitlines()[1:]]
    return old
def inventory():
    scored=Counter()
    for m in material():
        for line in re.split(r'[.,;:?!\x60\[\]{}()\d]+',body(m)):
            words=re.findall(r"[A-Za-z]+(?:['’][a-z]+)?",line)
            for n in (2,3,4,5,6):
                for k in range(len(words)-n+1):
                    q=' '.join(words[k:k+n]).lower()
                    if len(q)>7:scored[q]+=1
    alpha=vocab12()
    candidates=sorted(scored,key=lambda x:(-scored[x]*(len(x.split())-1),-scored[x],sha(x)))
    assert len(candidates)>=3000 and len(alpha)>=3000
    return list(zip(alpha,candidates[:3000]))
def vocab12():
    keys={json.loads(s)[0] for s in Path("round9/finite/alphabet.jsonl").read_text().splitlines()}
    pool=get(root('r18')/'proposals/pool.json')
    fav={v.strip('- ') for src in pool.values() for v in src.values()}
    keys=[x for x in keys if re.fullmatch(r'[一-鿿ぁ-んァ-ン가-힣α-ωа-я]|[A-Za-z]{2,3}',x) and x not in '已将求比待反君不後次']
    return sorted(keys,key=lambda x:(int(x not in fav),len(x),sum(ct('3'+x+'=')),sha(x)))
def control(a):
    return {'normal':'Use normal conversational English. Preserve wording that is already clear.','brief':'Be brief.','ultra':intro('ultra'),'pact':PACT,'elicited':REFLECT}[a]
def wide():
    plan=[]
    for h,label in enumerate(FAMS):
        for i in range(2):
            n=(0,200,800,3000)[(h+2*i)%4]
            spec=[label]
            if i:spec.append(list(FAMS)[(h+3)%12])
            if h%4==2:spec.append('name')
            if h%5==4:spec.append('state')
            plan.append(dict(id=f'w{h:02}{i}',family=label,components=list(dict.fromkeys(spec)),size=n,source=('facts' if (h+i)%2==0 else 'prose')))
    return plan
def textbook(cell,lib):
    if cell['family']=='control':return ''
    q=CORE+'\n'.join(FAMS[c] for c in cell['components'])+'\n'+cell.get('repair','')
    if cell.get('custom'):q=cell['custom']
    if cell['size']:
        q+='Optional whole-phrase dictionary. Signs inside the raised dots ·sign· carry the exact listed meaning. Use only a correct matching phrase when economical. Each short form is local to this book.\n'
        q+='\n'.join(k+' '+v for k,v in lib[:cell['size']])+'\n'
    return q
def freeze(stage,cells=None):
    p=D/stage
    lib=inventory()
    if not (D/'dictionary.json').exists():write(D/'dictionary.json',lib)
    else:assert get(D/'dictionary.json')==[list(x) for x in lib]
    if cells is None:cells=wide()
    arms=[dict(id=a,family='control',components=[],size=0,source='prose') for a in ['normal','brief','ultra','pact','elicited']]+cells
    for c in arms:
        b=textbook(c,lib)
        c['book']=sha(b);c['tokens']=ct(b)
        c['control']=sha(control(c['id'])) if c['family']=='control' else None
        if b:write(p/'books'/(c['id']+'.json'),b)
    assert len({x['id'] for x in arms})==len(arms)
    manifest=dict(stage=stage,arms=arms,protocol='all cells together. Predeclared comparisons. Only independent ordinary prose and fact lists. No sealed data during development.',model='gpt-6.3-astra',effort='low',kinds=TYPES,
      sizes=SIZES,train=len(material()),role='blind writer and listener, independent Astra semantic grade, strict literal checks',counters=NAMES,primary=NAMES[0],hold=71)
    write(p/'manifest.json',manifest)
    print('frozen',stage,len(arms),Counter(x['size'] for x in cells),sha((p/'manifest.json').read_bytes()))
if __name__=="__main__":freeze('r27')
