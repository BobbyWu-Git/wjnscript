"""WJNscript P1. Offline, lossless codec for one measured packet book plus arbitrary UTF-8.
This is a constrained composition experiment. Unknown text stays literal.
"""
import sys,re,argparse,zlib
from collections import Counter
from pathlib import Path
BOOK="""Fictional messages only. No tools. Every packet is exactly ATNFS without spaces. Each letter in that pattern names a position with its OWN alphabet. N is one decimal number, all other positions are single characters. Two characters before N and two after. Always interpret in English order S T F A, separated by spaces, inserting digits N into F. Keep words and punctuation exactly. If any part is outside the book use ~ and the complete unchanged original. Operator notices after a space always stay in full.
S subject:
s The login bug
e The lighting cue
. The page layout
" The glaze sample
, The train timetable
# The lens mount
v The irrigation plan
( The audio mix
d The stage curtain
! The gallery map
T predicate:
د is fixed.
ه is ready for review.
w has been revised.
ح failed inspection.
ر is still unchanged.
ا is now complete.
ल is back in use.
ج has been replaced.
م is under review.
ش is missing.
a passed inspection.
e has been restored.
א is running late.
b matches the original.
能 differs from the original.
待 is awaiting inspection.
ل is ready for comparison.
n has been set aside.
ร is back on schedule.
ง needs another revision.
F evidence:
+ All N tests passed.
( N tests failed.
= The last N measurements agree.
' I reproduced it N times.
_ Throughput rose by N percent.
- Throughput fell by N percent.
→ I forwarded N samples.
. I checked all N copies.
" The run took N minutes.
b We have N items in total.
a N items remain unfinished.
, I restored N entries.
% We rejected N percent of the batch.
# The affected batch is N.
@ The next slot is at N.
? Did you check all N copies?
! I found N discrepancies.
: I recorded N observations.
d We need N more samples.
/ I split it into N parts.
A next action:
و I need your review before I proceed.
e Please repeat the check before handover.
a I will send the comparison after review.
ก Please confirm which version to keep.
c I will compare the two versions next.
ي Please record the result before moving on.
v I will check again after the next run.
ท Please explain what changed since yesterday.
ا I disagree with repeating the entire run.
ค Can you reproduce this on your side?
ص Please keep the original for comparison.
ر I will prepare a replacement today.
等 I will wait for your reply before continuing.
ل Please update the shared record after review.
功 I will check the original before making changes.
ب Please compare this with yesterday's sample.
क I will return it after the inspection.
ح I recommend keeping the current version.
i Please tell me who should handle the next step.
د I will document the cause after verification."""
abc={};tab=None
for _line in BOOK.splitlines()[1:]:
    if _line.endswith(':'):
        tab=_line[0];abc[tab]={}
    else:
        _letter,_word=_line.split(' ',1)
        abc[tab][_letter]=_word
inv={k:{v:s for s,v in t.items()} for k,t in abc.items()}
def _options(k):
    return '(?:'+'|'.join(re.escape(s).replace('N',r'[0-9]+') if k=='F' else re.escape(s) for s in inv[k])+')'
# Only single, identifier-like subjects are eligible for a new name. No natural language is hidden inside an alias.
label=r'[A-Za-z0-9_./-]{16,192}'
target=re.compile('('+_options('S')+'|The '+label+') ('+_options('T')+') ('+_options('F')+') ('+_options('A')+r')( .*)?')
record=re.compile(r'(.)(.)([0-9]+)(.)(.)( .*)?')
def send_line(text,names):
    m=target.fullmatch(text)
    if m is None:return '~'+text
    s,t,f,a,tail=m.groups()
    k=inv['S'].get(s,names.get(s[4:]))
    if not k:return '~'+text
    n=re.search('[0-9]+',f)[0]
    return inv['A'][a]+inv['T'][t]+n+inv['F'][re.sub('[0-9]+','N',f)]+k+(tail or '')
def read_line(text,names):
    if text.startswith('~'):return text[1:]
    m=record.fullmatch(text)
    if not m:raise ValueError('malformed packet')
    a,t,n,f,s,tail=m.groups()
    try:
        subject='The '+names[s] if s in names else abc['S'][s]
        return ' '.join([subject,abc['T'][t],abc['F'][f].replace('N',n),abc['A'][a]])+(tail or '')
    except KeyError as e:raise ValueError('unrecognized sign or name') from e

# These are the exact alphabets measured in the stream experiment, including punctuation.
stream_keys=dict(S='abcdeghikl',T='abcdeghiklmnoprstuvy',F='abcdefhiklnoprstuv-_',A='abcdeghiklmnoprstuvy')
forward={k:dict(zip(abc[k],letters)) for k,letters in stream_keys.items()}
backward={k:{b:a for a,b in mapping.items()} for k,mapping in forward.items()}
def _convert(k,c,mapping):
    if k=='S' and 'A'<=c<='Z':return c
    try:return mapping[k][c]
    except KeyError as err:raise ValueError('unknown stream sign') from err
def stream_signal(line):
    if line.startswith('~'):return line
    m=record.fullmatch(line)
    if not m:raise ValueError('invalid source signal')
    a,t,n,f,s,tail=m.groups()
    return _convert('A',a,forward)+_convert('S',s,forward)+n+_convert('F',f,forward)+_convert('T',t,forward)+(tail or '')
def restore_signal(line):
    if line.startswith('~'):return line
    m=record.fullmatch(line)
    if not m:raise ValueError('invalid stream signal')
    a,s,n,f,t,tail=m.groups()
    return _convert('A',a,backward)+_convert('T',t,backward)+n+_convert('F',f,backward)+_convert('S',s,backward)+(tail or '')
def join_stream(items):
    groups=[];piece=[]
    for item in items:
        if ' ' in item or item.startswith('~'):
            if piece:groups.append(''.join(piece));piece=[]
            groups.append(item)
        else:
            piece.append(item)
            if len(piece)==40:groups.append(''.join(piece));piece=[]
    if piece:groups.append(''.join(piece))
    return '\n'.join(groups)
atom=re.compile(r'[a-z][a-zA-Z][0-9]+[a-z_-][a-z]')
def split_stream(line):
    if line.startswith('~'):return [line]
    base,space,tail=line.partition(' ')
    parts=[];at=0
    while at<len(base):
        hit=atom.match(base,at)
        if hit is None or len(parts)>=40:raise ValueError('malformed stream')
        parts.append(hit[0]);at=hit.end()
    if not parts or (space and len(parts)!=1):raise ValueError('ambiguous notice or empty stream')
    parts[-1]+=space+tail
    return parts
def stream_book():
    lines=[BOOK.splitlines()[0].replace('ATNFS','ASNFT')]
    for line in BOOK.splitlines()[1:]:
        if line.endswith(':'):k=line[0];lines.append(line)
        else:lines.append(forward[k][line[0]]+line[1:])
    lines.append('Join at most 40 packets on one line. A notice-bearing packet or literal escape always stands on its own line. Output one complete line per packet.')
    return '\n'.join(lines)
def checksum(text,stream=False):
    # Accidental error indicator, never authorization or authentication.
    return ('P2.' if stream else 'P1.')+format(zlib.crc32(text.encode('utf8'))%1000,'03d')
def encode(text,stream=False):
    lines=text.split('\n')
    eligible=Counter()
    for line in lines:
        m=target.fullmatch(line)
        if m and m[1] not in inv['S']:eligible[m[1][4:]]+=1
    names={};available=iter('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    for v,count in eligible.items():
        if count>=2 and len(names)<26:names[v]=next(available)
    head=[checksum(text,stream)]+['@'+k+'='+v for v,k in names.items()]
    contents=[send_line(l,names) for l in lines]
    wire=join_stream(stream_signal(x) for x in contents) if stream else '\n'.join(contents)
    packet='\n'.join(head+[wire])
    if decode(packet)!=text:raise ValueError('round trip changed source')
    return packet
def decode(packet):
    head,*lines=packet.split('\n')
    if not re.fullmatch(r'P[12]\.[0-9]{3}',head) or not lines:raise ValueError('missing batch check')
    stream=head.startswith('P2.')
    names={};out=[]
    for line in lines:
        m=re.fullmatch(r'@([A-Z])=('+label+r')',line)
        if m:
            if out or m[1] in names or m[2] in names.values():raise ValueError('duplicate or late name')
            names[m[1]]=m[2]
        elif stream:out.extend(read_line(restore_signal(x),names) for x in split_stream(line))
        else:out.append(read_line(line,names))
    if not out:raise ValueError('missing body')
    value='\n'.join(out)
    if checksum(value,stream)!=head:raise ValueError('receipt mismatch, request the full message')
    return value
def check(packet,reply):
    return decode(packet)==reply
def cli(args):
    p=argparse.ArgumentParser(prog='wjnscript')
    p.add_argument('verb',choices=['pack','unpack','verify','book'])
    p.add_argument('path',type=Path,nargs='?')
    p.add_argument('reply',type=Path,nargs='?')
    p.add_argument('--stream',action='store_true')
    opts=p.parse_args(args)
    if opts.stream and opts.verb not in ('pack','book'):p.error('--stream is for pack or book')
    if (opts.verb!='book')!=(opts.path is not None) or (opts.verb=='verify')!=(opts.reply is not None):
        p.error('Use book, pack SOURCE, unpack PACKET, or verify PACKET RECEIPT.')
    try:
        if opts.verb=='book':
            value=('P2. ' if opts.stream else 'P1. ')+'The header is a batch check. An @A=identifier line binds A as a subject until batch end. Read a bound subject as The followed by its identifier.\n'+(stream_book() if opts.stream else BOOK)+'\n'
        else:
            s=opts.path.read_bytes().decode('utf8')
            if opts.verb=='pack':value=encode(s,stream=opts.stream)
            elif opts.verb=='unpack':value=decode(s)
            else:
                if not check(s,opts.reply.read_bytes().decode('utf8')):raise ValueError('full text differs, request the original')
                value='Exact receipt.\n'
        sys.stdout.buffer.write(value.encode('utf8'))
        return 0
    except (ValueError,OSError) as e:
        print('Cannot verify this message.',e,file=sys.stderr)
        return 1
