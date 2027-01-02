"""WJNscript plain reader. Only the supplied stream, the selected grammar and its job record are needed."""
import json,re,sys
from pathlib import Path
def cap(s):return s[:1].upper()+s[1:]
def fields(record):
    return {letter:('the '+s if s[:1].islower() or ' ' in s else s)
            for letter,s in re.findall(r'\b[1-9]([A-Z]) ([^,\n.]+)',record)}
def unit(record):
    m=re.search(r'(?:Times|Masses|Dimensions|Distances) in (\w+)|Times in (\w+)',record)
    return (m[1] or m[2]) if m else None
def literal_parts(line):
    return re.split(r'(`[^`]*`)',line)
def measurement(s,parts,u):
    def show(m):
        if not u:raise ValueError('missing measurement unit')
        items=[]
        for key,n in re.findall(r'([A-Z])(\d+(?:\.\d+)?)',m[0]):
            if key not in parts:raise ValueError('unknown measurement')
            items.append(parts[key]+' at '+n+' '+u)
        return ', '.join(items[:-1])+' and '+items[-1] if len(items)>1 else items[0]
    return re.sub(r'\b[A-Z]\d+(?:\.\d+)?(?: [A-Z]\d+(?:\.\d+)?)*\b',show,s)
def render(lines,record,book):
    parts=fields(record)
    hist={};names={}
    for turn,line in lines:
        if turn in hist or (hist and turn<=max(hist)):raise ValueError('unordered stream')
        if line.startswith('|'):
            plain=line[1:]
        else:
            ends=[m.start() for m in re.finditer(r'`[^`]*`|\|',line) if m[0]=='|']
            if ends:body,bar,tail=line[:ends[0]],True,line[ends[0]+1:]
            else:body,bar,tail=line,False,''
            if not body.strip():raise ValueError('empty message')
            def expand(s):
                ref=s.startswith('^')
                if 'ref' in book:
                    def earlier(m):
                        t=int(m[1])
                        if t not in hist or not hist[t]:raise ValueError('unavailable reference')
                        return hist[t]
                elif s.startswith('^'):raise ValueError('reference outside book')
                if 'bind' in book:
                    def alias(m):
                        k,v=m.groups()
                        if v:
                            if k in names:raise ValueError('name already bound')
                            names[k]=v
                        if k not in names:raise ValueError('missing name')
                        return names[k]
                    s=re.sub(r'\b([z])\b(?:\[([^\[\]]+)\])?',alias,s)
                if 'case' in book:
                    s=re.sub(r'\b[A-Z][a-z]+\b',lambda m:'the '+m[0].lower() if m[0] not in re.findall(r'\b[A-Z][a-z]+\b',record.split('\n')[-1].split('. ')[0] if parts else '') else m[0],s)
                if 'dot' in book:s=re.sub(r'\b([A-Z])\.(?=[a-z])',r'\1’s ',s)
                if 'measure' in book:s=measurement(s,parts,unit(record))
                def part(m):
                    if m[0]=='I':return 'I'
                    if m[0] not in parts:raise ValueError('unknown part '+m[0])
                    return parts[m[0]]
                s=re.sub(r'\b[A-Z]\b',part,s)
                for key,phrase in book.get('prefix',{}).items():
                    s=re.sub(r'(^|[.!?] )'+re.escape(key)+r' ?',lambda m:m[1]+phrase+' ',s)
                if ref:s=re.sub(r'^\^(\d+)\b',earlier,s)
                return s
            plain=''.join(v if i%2 else expand(v) for i,v in enumerate(literal_parts(body.strip())))
            plain=''.join(v if i%2 else re.sub(r'(^|[.!?] )([a-z])',lambda m:m[1]+m[2].upper(),v) for i,v in enumerate(literal_parts(plain)))
            if plain[-1] not in '.!?':plain+='.'
            if bar:plain+=' '+tail
        hist[turn]=re.split(r'\. |[?!] ',plain)[0].rstrip('.!?') if '|' not in line and '`' not in line else ''
        yield dict(turn=turn,message=line,plain=plain)
def rules(instructions):
    keys={'dot':'A.name','measure':'L12 B9','case':'Capitalized common','ref':'^3','bind':'z[words]'}
    opts={k:True for k,v in keys.items() if v in instructions}
    opts['prefix']=dict(re.findall(r'(?:^| )([!:<~?+]) ([^.]+)\.',instructions))
    return opts
def read_stream(path):
    doc=json.loads(Path(path).read_bytes())
    for job in doc['jobs']:
        for x in render(job['lines'],job['record'],rules(doc['instructions'])):yield dict(job=job['id'],**x)
if __name__=='__main__':
    for x in read_stream(sys.argv[1]):
        print(x['job'],x['turn'],x['message'],'=>',x['plain'])
