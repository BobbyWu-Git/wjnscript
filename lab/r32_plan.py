"""One R32 wave. No call to build or select the word palette."""
from r32_source import *
from r31_plan import COMMON,POS,NAMES as NEWNAME
ARMS=['ultra','champion','global','events','mix']
MEND="案 before an action means proposed only, not executed. Preserve who proposed it.\n"
EVENT="""A recurring whole event can be bound once as a lowercase name followed by a colon and its full actor, action and object. Use a fresh name for each new event or thing. On later turns the event name asserts that whole event again. A correction, condition or changed value needs its own words. Reset names between jobs.
"""
FREE="""Ordinary literal words may come from any language you know, if the word is one token and carries exactly the intended meaning. Interpret them naturally. Keep proper names, code, numbers and protected sentences unchanged. Keep the registered part and event names.
"""
def palette():
    w=get(D32/'admitted.json')
    # Remove proper names, function clitics easily confused with a handle and collisions with the shared grammar.
    return [k for k in w if k not in set("完改比反前後将案") and not (k.isascii() and len(k)==1) and k not in ['许可','son','say','de','den','nin','ال']]
def books():
    core=COMMON+POS+NEWNAME+MEND
    b=core+FREE
    choose="""When a familiar foreign word from this prepriced list is shorter or tied and precise, use it instead of its English counterpart. Use no other foreign lexical forms. Join Han characters directly to their neighbors. Choose from this list of allowed spellings, not definitions. The reader gets NO list:
"""+' '.join(palette())+'\n'
    return {'ultra':(intro('ultra'),''),'champion':(core,core),'global':(b+choose,b),'events':(core+EVENT,core+EVENT),'mix':(b+EVENT+choose,b+EVENT)}
def plan():
    baseline=get(Path('round13/manifest.json'))['books']['names']
    c=COMMON+POS+NEWNAME
    assert baseline['digest']==sha(c+chr(92)+'n'+c)
    assert get(D32/'inputs.json')==notes()
    assert ct('案')==(1,1,1,1)
    assert all(all(ct(w)[k]==1 for k in (0,2,3)) for w in palette())
    roster=books()
    for k,(a,b) in roster.items():
        if k!='ultra':save(D32/'books'/(k+'.txt'),a)
        if b:save(D32/'books'/(k+'-reader.txt'),b)
    doc=dict(arms=ARMS,counts=LENGTHS,shown='mix',price_source=sha((D32/'priced.json').read_bytes()),word_count=len(palette()),
        criterion='Whole new message in six or fewer standalone o200k tokens, with a correct blind read and full notice. Report sign-only and all-four separately.',
        books={k:dict(writer=ct(a),reader=ct(b),digest=sha(a+chr(92)+'n'+b)) for k,(a,b) in roster.items()},
        roles='All new private facts, unexpanded sender reply, no draft, same records, fresh independent Astra low readers. One predeclared batch. First ten from the mix.',model='gpt-6.3-astra',effort='low',rolesign='案')
    write(D32/'manifest.json',doc);print(doc['word_count'],[(k,v['writer'][0],v['reader'][0]) for k,v in doc['books'].items()])
if __name__=='__main__':plan()
