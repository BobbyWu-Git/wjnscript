"""Unscored illustrations only. Prepared after the missing mix writer. Never fill a trial cell with these."""
from r32_trial import *
from guard11 import wait_room
sample = """H AP=147 BP=149
S同order?
→place v:黑 velvet strip behind A;将准备B
A装; C在D下6
v visible in M仅during转
I确认 L reflection无 when v folded inward
T停後 half turn; v caught下rim. Do not restart until I clear the rim.
I案 shorten v by 12; →assess first
改C上clearance=4 not 6; first reading漏base shim
反raising D; prefer flatter糖叶"""
def demo():
    wait_room()
    p=get(D32/'inputs.json')
    notes=sample.splitlines()
    assert len(notes)==10 and all(m['notice'] in line for line,m in zip(notes,p))
    roster=set(palette())|set('完改比反前後将案')
    for s in re.findall(r'[\u3400-\u9fff]+',sample):
        assert re.fullmatch('(?:'+'|'.join(roster)+')+',s),s
    u=answer(get(D32/'arms/ultra/writer.json'))
    y=u.splitlines(keepends=True)
    assert y[26].startswith("Breeze passed inside north mark on first lap.")
    y[26]='b:'+y[26]
    for i in (38,50):
        phrase='Breeze again passed inside north mark on first lap.'
        assert y[i].startswith(phrase)
        y[i]=y[i].replace(phrase,'b.',1)
    alt=''.join(y)
    base=ct(u);after=ct(alt);print('ultra',base,'event only',after)
    basic=dict(label="Illustration only. No trial response or meaning score.",first_ten=[dict(line=s,meaning=t['facts'],notice=t['notice'],tokens=ct(s)) for s,t in zip(notes,p)],sample_tokens=ct(sample),ultra=base,
        record=ct(context()),notice_total=[sum(ct(t['notice'])[j] for t in p) for j in range(4)],
        event_in_ultra=after,event_lines=[y[i] for i in (26,38,50)])
    print('sample',ct(sample),basic['record'],basic['notice_total'])
    write(D32/'illustration.json',basic)
if __name__=='__main__':demo()
