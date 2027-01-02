"""The open line: one message about anything outside a shared repository.

    bug: new ref each render, re-render. useMemo

A known first word, a colon, then the fact in the sender's own few words. The program checks the first word
and the single line, and hands the rest on letter for letter. It can't check a name or a fact in it."""
import sys
from pathlib import Path

VERBS=('bug','changed','fixed','blocked','reject','run','ask','review','note')
RULE='One line: bug, changed, fixed, blocked, reject, run, ask, review or note, a colon, then the fact in the fewest plain words. No backticks, no closing period. Keep reason, remedy, names, numbers and every not, never, no, only. Warnings in full sentences.'
def parse(line):
    verb,colon,text=line.partition(': ')
    if not colon or verb not in VERBS:raise ValueError('open line needs one of: '+', '.join(VERBS)+', then a colon and a space')
    if not text or text!=text.strip() or any(ord(c)<32 or c in '\x7f\x85\u2028\u2029' for c in text):raise ValueError('open line needs one line of text without outer spaces')
    return verb,text
def line(verb,text):
    out=f'{verb}: {text}'
    if parse(out)!=(verb,text):raise ValueError('open line changed')
    return out
def check(text):
    """Every line of a text, or a ValueError that names the first bad one. Blank lines are skipped."""
    found=[]
    for n,x in enumerate(text.replace('\r\n','\n').split('\n'),1):
        if not x.strip():continue
        try:found.append(parse(x))
        except ValueError as e:raise ValueError(f'line {n}: {e}') from None
    if not found:raise ValueError('no line to check')
    return found
def cli(args):
    if args==['--rule']:print(RULE);return 0
    if len(args)>1 or (args and args[0].startswith('-') and args!=['-']):
        print('error: open needs one FILE, or --rule',file=sys.stderr);return 2
    try:
        raw=Path(args[0]).read_bytes() if args and args!=['-'] else sys.stdin.buffer.read()
        found=check(raw.decode('utf-8-sig'))
    except (OSError,ValueError) as e:print('error:',e,file=sys.stderr);return 1
    sys.stdout.buffer.write(''.join(line(*x)+'\n' for x in found).encode());return 0
