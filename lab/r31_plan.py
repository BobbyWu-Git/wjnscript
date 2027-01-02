"""One fixed trial. Records and grammar precede all new private events."""
from r11_lang import ct,NAMES,TYPES,intro,random,Path,json,write,get,sha
from r8_report import save
D31=Path('round13')
ARMS=['normal','ultra','brief','position','names','digits','mix']
RECORDS=[
"""Speedcubing meet, independent score check. I record attempts and you reconcile the board. We agreed to compare the two timer slips before locking the heat. The board still shows the provisional result.
1A amber competitor, 2B blue competitor, 3T timer, 4L left slip, 5R right slip, 6S scoreboard, 7H current heat, 8J lead judge, 9P posted result. Times in seconds. Only the judge can authorize publication. Open: reconcile, then lock.""",
"""Hanging mobile commission. I balance the mobile and you handle installation. The top frame already hangs level. We planned to weigh both sides, position the counterweight, test the spin and inspect the display. Trial pieces stay removable.
1A left arm, 2B right arm, 3C counterweight, 4D brass disc, 5E glass pendant, 6F top frame, 7G center joint, 8H display stand, 9T spin test. Masses in grams, distances in mm. Open: final balance and installation decision.""",
"""Postage stamp exchange. I catalogue incoming lots, you coordinate the exchange desk. We agreed to count each envelope, check each stamp against the printed catalogue, reconcile the ledger, print labels and then display the lots. We have a scanner and a configurable sorting rule. Each lot has one tray. We already set aside the empty display trays. Keep duplicate stamps separate from originals. The curator alone can release a disputed item.
1A Alpine lot, 2B Bridge lot, 3C Coastal lot, 4D duplicate tray, 5L ledger, 6P label printer, 7S scanner, 8K printed catalogue, 9X display. Unqualified counts are stamps. Open: identify discrepancies, resolve exceptions, confirm readiness."""
]
LENGTHS=(2,10,50)
# First twelve turns represent every type before repeating the balanced cycle.
def schedule():
    initial=[9,3,0,1,2,4,5,6,7,8,10,11]
    order=[TYPES[i] for i in initial];rng=random.Random(31013)
    for _ in range(4):
        a=TYPES.copy();rng.shuffle(a);order.extend(a)
    order.extend([TYPES[2],TYPES[6]])
    return [order[:2],order[2:12],order[12:]]
def author(i):
    return """Independent fictional scenario design. No tools, apps or outside actions. Your job is to invent changing private work facts in the following existing situation. This is not dialogue. Generate terse factual notes, not finished English messages, not a template. Use the ordinary full names of things, no shorthand from the inventory. Same reporting person throughout. The other person learns each update before the next one. Use existing shared knowledge and authentic new observations, surprises and corrections. Some events should be simple. Others should introduce new things that recur. Vary what needs saying. Usually one or two concrete new facts, a practical next action or question where it makes sense. Keep responsibility and order clear. No personal information, named people, real companies or sensitive topics. For a code change use a literal small equipment setting or formula. Do not use a pipe in the formula.
Provide exactly """+str(LENGTHS[i])+""" numbered lines. Each line is the private facts in natural fragments, roughly 6 to 18 words, including the necessary next step when present, then | then a dash. If a warning, prohibition, permission, approval requirement or doubt is NEW on that turn, put it exclusively after the pipe as a full standalone sentence instead of a dash. Use such sentences on about one line in five. No explanations. Do not restate the plan.
Shared situation:
"""+RECORDS[i]+"\nRequired types in order:\n"+'\n'.join(f'{n}. {k}' for n,k in enumerate(schedule()[i],1))
COMMON="""Each part has two aliases. In 3C the part is C or digit 3. Use the letter unless a triple is specified. A new topic may be literal. Adjacent clauses share the most recent unambiguous subject. A plain value uses the record default unit. Never guess. Keep amounts, real units that differ, code, names, responsible actor and order. Use literal words where the language lacks a sign.
"""
POS="""Read left to right: subject, event and value, then any next step. Event signs: = is or measured, + I completed, 完 passed or ready, × failed, ↑ rose by, ↓ fell by, 改 correction, 比 compared to, 反 I disagree, 前 before, 後 after. → you do next, 将 I will, ? asks you. The event or action can take a literal argument. Separate thoughts by ; only if needed.
"""
NAMES="""For a genuinely recurring new item, write a lowercase letter and : then its full name on first use. Thereafter that letter means the item until this job ends. Never abbreviate beyond what the recipient knows.
"""
NUM="""A leading group of exactly three digits encodes part, event, response. First digit = part from record, 0 means literal topic or current subject. Second: 0 literal statement, 1 I completed, 2 current value, 3 passed, 4 failed, 5 increase by, 6 decrease by, 7 correction, 8 I disagree, 9 I found. Third: 0 no additional action, 1 please do, 2 I will, 3 I ask whether, 4 please check, 5 please compare, 6 I will retry, 7 please confirm, 8 I propose, 9 question. Arguments follow the triple. Use a slash before a response argument. Keep leading zeros. A normal quantity is not a command.
"""
MIX="""Preferred form is a letter for the part, a sign for what happened, a literal value if new, and a sign for the next step. = is or measured, + I completed, 完 passed, × failed, ↑ rose by, ↓ fell by, 改 corrects, 反 I disagree, → you do, 将 I will, ? asks. A triple is optional when shorter. For new recurring items bind a lowercase name once with a colon. Drop obvious shared context, never a new fact. Do not use extra marks between obvious slots.
"""
def books():
    return {'normal':('Write ordinary natural English.',''),'brief':('Be brief.',''),'ultra':(intro('ultra'),''),
    **{k:(s,s) for k,s in [('position',COMMON+POS),('names',COMMON+POS+NAMES),('digits',COMMON+NUM),('mix',COMMON+MIX+NUM)]}}
def freeze():
    roster=books()
    for k,(a,b) in roster.items():
        if k!='ultra':save(D31/'books'/(k+'.txt'),a)
    save(D31/'records.txt','\n\n'.join(RECORDS))
    doc=dict(arms=ARMS,types=schedule(),counts=LENGTHS,shown='mix',short='At most 6 o200k tokens for the entire standalone line, correct action and all facts. Also report strict sign-only counts and all-counter sensitivity.',sources=[sha(author(i)) for i in range(3)],records=[ct(r) for r in RECORDS],books={k:dict(writer=ct(a),reader=ct(b),digest=sha(a+'\\n'+b)) for k,(a,b) in roster.items()},order='Single frozen wave. First ten from mix in order regardless of outcome. Complete unchanged notices charged at both boundaries. No service relay. No repeated attempts.',model='gpt-6.3-astra',effort='low')
    write(D31/'manifest.json',doc)
    print('frozen',sha((D31/'manifest.json').read_bytes()),doc['records'],[(k,v['writer'][0],v['reader'][0]) for k,v in doc['books'].items()])
if __name__=='__main__':freeze()
