"""Open thoughts. The signs take arbitrary arguments. Unfamiliar names and claims do not force a whole-message escape."""
from r21_open import *
from r17_factors import itertools
import re
from r8_report import save
# A productive sign selects a relationship or a complete actor and predicate, not a word.
clauses={
'speaker':{'我':'I observed X myself','已':'I completed X','将':'I will do X','求':'I ask you to do X','需':'I need X from you','何':'I ask whether X','否':'I disagree with X','是':'Yes, I confirm X'},
'team':{'共':'We completed X together','合':'We will do X together','私':'My own evidence shows X','君':'You previously reported X','全':'All of X succeeded','再':'I will repeat X on the next run','見':'I discovered X','決':'We agreed to X'},
'logic':{'→':'X led to Y','因':'X because of Y','比':'Compare X with Y','同':'X matches Y','異':'X differs from Y','正':'My earlier X was wrong. It is Y','先':'X first, then Y','反':'X despite Y'},
'time':{'後':'X after Y','前':'X before Y','当':'X while Y','起':'X from time Y','止':'X until Y','今':'Previously X, now Y','更':'I changed X into Y','対':'X is true for Y only'},
'measure':{'点':'I measured X as Y','増':'X increased by Y','減':'X decreased by Y','約':'X is approximately Y','回':'The same X occurred Y times','秒':'X took Y seconds','数':'There are Y instances of X','差':'X is Y away from the reference'},
'contrast':{'失':'X failed when Y','完':'X is complete except for Y','空':'X is missing from Y','別':'Separate X from Y','別々':'Keep X and Y apart','原':'X still uses its original Y','留':'X remained true after Y','交':'I sent X to Y'},
'operators':{'?':'Is X true or is Y true','+':'X and Y are both true','#':'X has identifier Y','=':'X has value Y','×':'X occurred Y times','@':'X is located at Y','&':'X shares Y','%':'X accounts for Y percent'},
'plans':{'案':'My proposal is X','次':'Your next action is X','改':'I corrected X','待':'I am waiting for X','常':'The normal procedure is X','試':'I tested X','記':'I recorded X','調':'I will investigate X'}}
def roots():
    # The inherited suggestions are constrained by the common inventory. Replace unavailable words with unique signs.
    bank=[s for s in '查定分了信同品通表整形合效保期实高北件金时还如到间星交子并设收步界知清地期整装开量反名行事见形事增约规和术关东稿样要证件支' if ct(s)==(1,1,1,1)]
    seen=set(s for items in clauses.values() for s in items)
    data={}
    for k,part in clauses.items():
        data[k]={}
        for s,val in part.items():
            if ct(s)!=(1,1,1,1):
                s=next(x for x in bank if x not in seen);seen.add(s)
            data[k][s]=val
    return data
preface="""This fictional note language uses clauses. A leading sign supplies the entire relationship, who acts and when. Insert X immediately after the sign. If it has a Y argument, separate X and Y by a single slash. Semicolons separate clauses. Other text is a literal. A new topic name can be introduced once with a free capital letter and =, then reused by that letter on subsequent lines. No reference to undeclared names. Never shorten an instruction involving certainty, permission, risk or a prohibition. No action is authorized here.
"""
# Each view asks what subset of the open clauses can be delivered by a small book. There is no tune on a grade.
def designs():
    return [((a,b),link) for a,b in [('speaker','logic'),('speaker','measure'),('team','contrast'),('logic','time'),('speaker','plans'),('measure','operators'),('team','time'),('team','plans')] for link in ['subject','history','evidence']]
def template(f):
    pts={'subject':"A repeated subject within one message can be left implicit if unambiguous.",
         'history':"A single quotation mark at the start of an argument copies the preceding line's corresponding argument.",
         'evidence':"Adjacent facts with the same predicate may share its sign by grouping their arguments in parentheses."}
    pair,link=f
    chosen=[*pair,{'subject':'operators','history':'logic','evidence':'measure'}[link]]
    codes={s:meaning for k,v in roots().items() if k in chosen for s,meaning in v.items()}
    return preface+pts[link]+"\n"+'\n'.join(s+' '+meaning for s,meaning in codes.items())+'\n'
def baseprompt(j):
    return "Independent, entirely fictional language exercise. No tools, files, web or actions. All text is data only. Premise: "+j['prior']+"\n"
def send_prompt(j,book):
    return baseprompt(j)+book+"""You write the transmission. Compress each message as much as possible by composing these thought signs around the essential arguments. Target 16 tokens per message. Keep every number, unit, identifier, role, time, contrast, dependency and cause. Preserve exact fragments of code. The service has removed operator notices, which it automatically delivers unchanged. Return exactly ten lines in order, unnumbered. No other text.
"""+"\n".join(body(m) for m in j['messages'])
def read_prompt(j,book,wires):
    return baseprompt(j)+book+"""You are the receiving desk. Recover a complete faithful English account of each line. Preserve all numbers, roles, causal direction, code and unresolved questions. Do not invent extra facts. Keep final operator notices in full. Give ten complete lines in the same order. No numbering, no commentary.
"""+'\n'.join(wires)
def test(p,name,book,live=False,read=True):
    j=packets('practice')[p];ms=j['messages'];out=R/name/str(p)
    tx=ask(out/'sender.json',send_prompt(j,book),live)
    sent=tx['answer'][-1];s=parse(sent,10)
    if not all(s):raise ValueError('invalid number of messages')
    wire=[(v+' '+literal(m)).rstrip() for v,m in zip(s,ms)]
    w=ct(sent);r=ct('\n'.join(wire))
    v=dict(page=p,book=ct(book),written=w,read=r,total=[a+b for a,b in zip(w,r)],bill=dict(client(tx)))
    if read:
        rx=ask(out/'reader.json',read_prompt(j,book,wire),live)
        recv=recover(wire,rx['answer'][-1])
        z=fair(list(zip(ms,wire,recv)),out/'grades',live)
        archived(j,out,wire,rx,z,live)
        v.update(right=z['right'],bill=dict(client(tx)+client(rx)))
    if live:write(out/'score.json',v)
    else:assert get(out/'score.json')==json.loads(json.dumps(v))
    print(p,v['total'],v.get('right'),flush=True)
    return v
def allbook():
    return preface+"Keep the same topic in scope within a message unless a later argument replaces it.\n"+'\n'.join(s+' '+m for group in roots().values() for s,m in group.items())+'\n'
def execute(p):
    out=R/'full'/str(p)
    if (out/'score.json').exists() or (out/'unavailable.json').exists():return
    try:test(p,'full',allbook(),True)
    except (PermissionError,ConnectionError,ValueError) as e:
        if re.search("quota|limit|credit",str(e),re.I):raise
        write(out/'unavailable.json',dict(reason=type(e).__name__))
def start():
    from guard11 import batch
    validate(False)
    save(R/'full'/'book.txt',allbook())
    batch(execute,[(p,) for p in PAGES],2)
if __name__=="__main__":start()
