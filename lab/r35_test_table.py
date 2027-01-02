"""Final table of the small test from the receipts."""
import json,statistics as st
from r35_test_data import READ,WRITE,read_prompt,write_prompt,D,deck,nm,P,FORMS as FM
from r35_codec import unwords
from r35_test_score import lines
from counters import counts
ct=lambda s:counts(s)[0]
S=json.loads((D/'score.json').read_bytes());START=18415;out={}
frame_r=ct(read_prompt('normal').replace('\n'.join(f"{p['number']}. {p['normal']}" for p in P),''))
frame_w=ct(write_prompt('normal').replace(WRITE['normal'],''))
for f in FM:
    r=[x for x in S if x['form']==f and x['side']=='read'];w=[x for x in S if x['form']==f and x['side']=='write']
    wrote=[x['visible'] for x in w];m=lambda k,v:st.mean(x[k] for x in v)
    a=dict(runs_read=len(r),runs_write=len(w),wrote=st.mean(wrote),wrote_range=[min(wrote),max(wrote)],write_rules=w[0]['input']-START-frame_w,read=r[0]['input']-START-frame_r,
      thinking=[x['thinking'] for x in r+w],wrong_read=[len(x['wrong']) for x in r],wrong_write=[len(x['wrong']) for x in w],form_slips=[x['refused'] for x in w] if f=='wjn' else None,
      sec_read=[x['seconds'] for x in r],sec_write=[x['seconds'] for x in w],whole=m('input',r)+m('visible',r)+m('input',w)+m('visible',w))
    a['form']=a['wrote']+a['write_rules']+a['read']
    # credits with the same cache for every form: only the part that differs by form
    a['form_credits']=(a['wrote']*1000+(a['write_rules']+a['read'])*200)/1e6
    a['whole_credits']=((m('input',r)+m('input',w))*200+(m('visible',r)+m('visible',w))*1000)/1e6
    out[f]=a;print(f,json.dumps(a))
print('frames',frame_r,frame_w)
(D/'table.json').write_bytes((json.dumps(out,indent=1)+'\n').encode())
def soft(l):
    """What a more forgiving reader would do: drop a closing period after a reason, join a repeated ok."""
    if l.startswith('tested ') and ', ' in l and 'fail' not in l and l.count(' ok')>1:l=l.replace(' ok, ',' ')
    return l
L=lines(json.loads((D/'runs/write-wjn-1.json').read_bytes())['answer'][-1]);good=0
for i,l in L.items():
    for c in (l,soft(l),soft(l).rstrip('.')):
        try:
            if unwords(deck[i-1][1],c,nm)==deck[i-1]:good+=1;break
        except Exception:pass
print('forgiving reader accepts',good,'of 60')
