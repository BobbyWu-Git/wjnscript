"""Every new book addresses an observed R27 failure. No language may see an evaluation message in advance."""
from r27_plan import *
COMMON="""Compact any ordinary message. If a sign costs more than the words, use the words. Keep the exact technical noun, medium, measured axis, owner, time, modality and every code span. Do not upgrade plans, conditional questions or comparisons to assertions. Protective sentences stay verbatim.
"""
PARENTS={
'quote':"""Quote unfamiliar content in its original terminology. Compact clauses directly. Plain observations need no mark. A leading + means I completed, → I will, ? I ask. Keep full verb and object of a request.
""",
'index':"""Subject then state then next step. Unmarked subject is unchanged only if it still names the exact same object. Use 旧 for previously, 今 now, 次 next. Never supply a turn number. An earlier plan is not proof of completion.
""",
'merge':"""Use one compact sign for the thought when useful. A leading 已 means I did, 将 I will, 求 please do, ? a question, 反 I disagree. Leave concrete terms, conditions and quantities in their shortest recognizable original form. Introduce a name once only if it recurs enough to repay it.
""",
'number':"""If useful put one digit at clause start. 1 I completed, 2 I plan, 3 we did, 4 we plan, 5 you reported, 6 please do, 7 can you, 8 did you, 9 I recommend. Ordinary numbers keep their unit or surrounding phrase. Bare claims need no prefix. Order conveys sequence.
"""}
def mix28():
    cells=[]
    def add(name,family,src,body):
        cells.append(dict(id=name,source=src,family=family,components=[],size=0,custom=body))
    for k,v in PARENTS.items():add('repair-'+k,k,'facts' if k=='index' else 'prose',COMMON+v)
    for j,(k,v) in enumerate(itertools.combinations(PARENTS,2)):
        add('join'+str(j),k+'-'+v,'facts' if j%2 else 'prose',COMMON+PARENTS[k]+PARENTS[v])
    # An explicit transfer is available only when a real pre-existing input resides at the sender.
    # The program charges all of it to the reader. A hypothetical newly authored origin is also priced.
    for src in ['facts','prose']:
        add('attach-'+src,'attachment-'+src,src,COMMON+"""The originating notes already exist on the sending system. A lone = instructs it to forward that entire line unchanged to the recipient, paying the full reading cost. Use = when all the original details should be retained. Otherwise write the entire compact alternative yourself. The recipient never sees the routing mark. Keep a lone period as a period.
""")
    add('speech','speech','facts',COMMON+"""Use the shortest natural expression for each concept across languages. A clause with a trailing か is a question to you, た reports my completed step, ni requests your action and le records my next commitment. Other endings are literal. Only use when cheaper.
""")
    add('bare','bare','facts',"""One ultra-short phrase per thought. Keep each event, specific technical term, owner, number, timing, causality, code and request exactly recoverable. No framing marks. Use a short compound sign only when it actually helps.
""")
    return cells
if __name__=="__main__":freeze('r28',mix28())
