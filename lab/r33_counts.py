from pathlib import Path
import re,json,collections
def read(p):return json.loads(Path(p).read_bytes())
def source():
 for n in range(27,31):
  p=Path('round12/r'+str(n))
  rec=read(p/'frozen-input.json')
  for r in read(p/'graded.json')['rows']:
   if r['arm']=='ultra':yield n,r['conv'],r,rec[r['conv']]['prior']
 for n in (31,32):
  p=Path('round'+str(n-18))
  rec=(p/'records.txt').read_text(encoding='utf8').strip().split('\n\n')
  for r in read(p/'messages.json')['ultra']:yield n,r['case'],r,rec[r['case']]

from collections import Counter, defaultdict
import tiktoken
from counters import counts
from functools import lru_cache
D=Path('round15')
enc=tiktoken.get_encoding('o200k_base')
@lru_cache(None)
def cost(s):return len(enc.encode_ordinary(s))
def save(p,v):
 (D/p).write_text(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
def payload(rows,key):return '\n'.join(r[key] for r in rows)
def corpus():
 rows=[]; jobs={}
 bodies=(D/'clauses.txt').read_text(encoding='utf8').splitlines()
 for n,c,r,g in source():
  job=f'{n}.{c}';jobs[job]=g
  q=dict(wave=n,job=job,turn=r['turn'],wire=r['wire'],notice=r['notice'],facts=r['facts'],kind=r['kind'])
  if n<31:q['draft']=r['reference']
  else:q['clause']=bodies[(n-31)*62+sum(x['wave']==n for x in rows)]
  assert q['wire'].endswith(q['notice'])
  rows.append(q)
 assert len(rows)==408 and len(bodies)==124 and len(jobs)==37
 return rows,jobs

CATS=['Names','Repeat','Facts','Grammar','Protected']
FUN=set("""a an the and or but so yet if though although while as because despite when whenever where whether since before after until then instead than for by on to in at of with from up between during through into below above around against along beside behind beneath toward across per over under throughout without via that this those these my your our its their i me we us you he him her she it them they which what who how why does did do had have has is was am were are be been being will would can could should may there s ll re ve d""".split())
# Only repetitions of an earlier completed actor/action/object core in the same job.
CORES=['I waved silver pennant','Breeze passed inside north mark on first lap','we moved warehouse']
def annotate(rows):
 rules={k:re.compile(r'(?<!\w)(?:'+'|'.join(sorted(v.split('|'),key=len,reverse=True))+r')(?!\w)',re.I)
        for k,v in (l.split(' ',1) for l in (D/'nouns.txt').read_text(encoding='utf8').splitlines())}
 seen=defaultdict(dict);details=[]; totals=defaultdict(Counter)
 for j,r in enumerate(rows):
  job=r['job'];s=r['wire'];n=r['notice']
  trail='\n' if j+1<len(rows) and rows[j+1]['wave']==r['wave'] else ''
  seq=s+trail;tags=['Grammar']*len(seq)
  def mark(start,end,label):tags[start:end]=[label]*(end-start)
  for m in re.finditer(r'\w+|[⅛¼%$]',s):
   if m[0].lower() not in FUN:mark(*m.span(),'Facts')
  for m in rules[job].finditer(s):mark(*m.span(),'Names')
  for m in re.finditer(r'`[^`]+`|\d+(?:[:.]\d+)*',s):mark(*m.span(),'Facts')
  for core in CORES:
   m=re.search(re.escape(core).replace('Breeze','Breeze(?: again)?'),s[:len(s)-len(n)],re.I)
   if m:
    if core in seen[job]:
     mark(*m.span(),'Repeat');r['earlier']=seen[job][core]
    else:seen[job][core]=r['turn']
  if n:mark(len(s)-len(n),len(s),'Protected')
  ids=enc.encode_ordinary(seq);raw,starts=enc.decode_with_offsets(ids)
  assert raw==seq
  parts=[]
  for k,(idx,a,b) in enumerate(zip(ids,starts,starts[1:]+[len(seq)])):
   p=a
   while p+1<b and seq[p].isspace():p+=1
   tag=tags[p]
   totals[r['wave']][tag]+=1
   parts.append([idx,seq[a:b],tag])
  details.append(dict(job=job,turn=r['turn'],text=seq,tokens=parts))
 for k,c in totals.items():
  assert sum(c.values())==cost(payload([r for r in rows if r['wave']==k],'wire'))
 save('ownership.json',details);save('allocation.json',dict(totals))
 return totals
if __name__=='__main__':
 rows,jobs=corpus();print(annotate(rows));print([(r['job'],r['turn'],r.get('earlier')) for r in rows if 'earlier' in r])
