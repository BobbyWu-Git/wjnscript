"""After-the-fact cost attribution only. Never used to generate a receiver input."""
from r31_report import *
from r8_report import save
def estimate():
    z=get(D31/'messages.json');v=get(D31/'score.json')
    defs={'h':'temporary mounting hook','b':'blue suspension bridge stamp','g':'perforation gauge','f':'folded sheet','r':'sorting rule','l':'daylight lamp'}
    w=[x['wire'] for x in z['names']];text='\n'.join(w)
    assert list(ct(text))==v['names']['write']
    feed=text
    rows=[]
    for char,term in defs.items():
        marker=char+':'+term
        assert text.count(marker)==1
        def unname(t):
            p,q=t.split(marker);return p+term+re.sub(r'(?<!\w)'+char+r'(?!\w)',term,q)
        changed=unname(text);feed=unname(feed)
        mentions=len(re.findall(r'(?<!\w)'+char+r'(?!\w)',text))-1
        rows.append([char,term,mentions,*[2*(b-a) for a,b in zip(ct(text),ct(changed))]])
    rows.append(['all','six definitions',sum(r[2] for r in rows),*[2*(b-a) for a,b in zip(ct(text),ct(feed))]])
    print(rows)
    save(D31/'ALIASES.md','\n'.join(tab('# Did each introduced name repay its declaration?',['Sign','Expansion','Later uses','o200k saved','cl100k','Qwen','DeepSeek'],rows)+['Remove the inline declaration, expand each later use to the same literal words and reprice the two full pages. Negative means the sign cost extra. A cost diagnostic only, without another model or a claim of equivalent interpretation. This was not used to deliver any packet.']))
    notes=[]
    for k,t in z.items():
        for i,r in enumerate(t):
            if r['correct']:continue
            notes.append([k,i+1,r['meaning'],esc(r['facts']),esc(r['wire']),esc(r['read'])])
    save(D31/'MISSES.md','\n'.join(tab('# Every rejected interpretation, original grades',['Arm','Line','Grade','Original facts','Transmission','Listener'],notes)))
    print(len(notes))
    print('notices',sum(x['notice']!='' for x in z['mix']),[sum(x['correct'] for x in z[k] if x['notice']) for k in ARMS])
    print('meter minimum',min(json.loads(l)['freeGB'] for l in (D31/'meter.jsonl').read_text().splitlines()))
if __name__=='__main__':estimate()
