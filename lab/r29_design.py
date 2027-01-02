"""A different channel. A payload already held by the sending desk can travel with a native role sign.
No key or reference is available to the receiver service. Label and price this assumption separately."""
from r27_plan import *
from r28_design import PARENTS
roles={'我':'I ','将':"I'll ",'共':'We ','?':'Can you ','求':'Please ','已':"I've ",'反':'I disagree with ','何':'Could you ','我方':'We will ','改':'I changed ','需':'I need ','私':'My ','先':'I will ','合':"We'll ",'记':'I found ','要':'You ','想':"I'm ",'→':'Then ','是':'Yes, ','正':'Correction: '}
prefixes={s:v for s,v in roles.items() if len(s)==1 and ct(s)==(1,1,1,1)}
prefixes['+']='We will '
def defaultbook():
    return """Each entry starts with one sign, then the rest of a sentence as literal arguments. The sign replaces exactly the initial words listed below, with a space. A standalone = before a sentence means literal unchanged. Restore words at the beginning only. Keep all names, measurements, locations, timing, uncertainty, bans and permissions intact. Keep every unmarked sentence exactly as given.
"""+'\n'.join(k+' '+v.rstrip() for k,v in prefixes.items())+'\n'
def make29():
    base=defaultbook()
    cells=[]
    def add(label,fam,src,text):
        cells.append(dict(id=label,family=fam,source=src,components=[],size=0,custom=text))
    add('record','record','prose',base)
    add('native','native','prose',base+'Use the short signs with your own compact literal arguments, avoiding any ambiguous pronoun. Retain exact names, tense, causes and code. No extra marker when the original actor phrase is absent.\n')
    add('event','event','facts',PARENTS['quote']+'Use two parts: an observation with evidence, then a question or next action if present. No role sign if the literal argument already states it. Preserve every named object, quantity, condition and commitment.\n')
    add('splice','splice','prose',"""The marks designate whole thoughts. A leading + means I completed, → I will, ? a request or question and = observed state. Place short literal arguments immediately after each. Use names once when possible but never drop a modifier needed to identify the object. Keep code, conditions and timing verbatim. Do not infer a plan was executed.
""")
    return cells
if __name__=='__main__':
    freeze('r29',make29())
