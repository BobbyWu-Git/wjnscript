"""Candidate harvest. The languages are mnemonic sources, not asserted translations."""
from r18_matrix import *
languages=[
['Mandarin Chinese','Japanese','Korean','Vietnamese'],
['Hindi','Bengali','Indonesian','Thai'],
['Turkish','Finnish','Hungarian','Swahili'],
['Arabic','Persian','Hebrew','Greek'],
['Spanish','Portuguese','French','Italian'],
['German','Dutch','Russian','English'],
['Inuktitut','Quechua','Zulu','Georgian']]
def meanings():
    d=entries()[1]
    d['M']=['I am the actor','you are the actor','our group is the actor','completed previously','happening now','planned next','assert','negate','ask a question','confirmed','uncertain','still waiting']
    return {f'{k}{i}':v for k,vs in d.items() for i,v in enumerate(vs)}
def prompt(L):
    return """Fictional linguistics exercise. No tools, web or external action. We are designing a multilingual mnemonic notation. For each concept propose a compact mnemonic sign in each of these languages in order: """+', '.join(L)+""". Prefer actual brief native words, meaningful characters, short syllables or established grammatical endings. Each may suggest an entire phrase and need not translate it literally. Use the usual native script. Give a dash if unsure. The M items are sound or suffix candidates for grammatical changes, preferably a single spoken syllable. Output one line per concept, in order, no explanation. Format exactly ID|sign|sign|sign|sign . Never insert pipes inside a sign. No digits in signs.
"""+"\n".join(k+' '+v for k,v in meanings().items())
def fetch(live=False):
    from guard11 import guard
    from cloud11 import cloud
    folder=P18/'proposals'
    tasks=[dict(id=f'language{i}',out=folder/f'{i}.json',prompt=prompt(L)) for i,L in enumerate(languages)]
    for k in range(0,len(tasks),3):
        if live:
            guard('global signs '+str(k))
            cloud([v for v in tasks[k:k+3] if v['id']!='language5'],'global18',group='different')
    signs={k:{} for k in meanings()}
    for i,t in enumerate(tasks):
        if i==5:continue  # unavailable, no retry
        doc=get(t['out']);assert doc['prompt']==sha(t['prompt'])
        for row in doc['answer'].splitlines():
            cols=[s.strip() for s in row.strip('| ').split('|')]
            if len(cols)!=5 or cols[0] not in signs:continue
            for name,w in zip(languages[i],cols[1:]):
                if w and w not in ('-','—','?') and not any(ch.isdigit() for ch in w):
                    signs[cols[0]][name]=w
    print('meanings',len(signs),'languages',sum(map(len,languages)),'min',min(map(len,signs.values())),'received',sum(map(len,signs.values())))
    if live:write(folder/'pool.json',signs)
    else:assert get(folder/'pool.json')==signs
if __name__=='__main__':fetch('live' in sys.argv)
