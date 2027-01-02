"""Read the stored real messages and their independent receipts offline. No provider dependencies."""
import json,argparse
from pathlib import Path
def records(stage='r30',arm='winner'):
    file=Path(__file__).parent/'round12'/stage/'graded.json'
    return [r for r in json.loads(file.read_bytes())['rows'] if r['arm']==arm]
def print_record(r):
    if r['notice'] and r['notice'] not in r['wire']:raise ValueError('Missing protective sentence')
    return '\n'.join((f"Conversation {r['conv']+1}, turn {r['turn']}",'Delivered  '+r['wire'],'Original   '+r['reference'],'Received   '+r['received'],'Meaning    '+r['verdict']))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--stage',default='r30')
    p.add_argument('--arm',default='winner')
    p.add_argument('--conversation',type=int)
    p.add_argument('--turn',type=int)
    a=p.parse_args()
    for r in records(a.stage,a.arm):
        if a.conversation is not None and a.conversation!=r['conv']+1:continue
        if a.turn is not None and a.turn!=r['turn']:continue
        print(print_record(r),end='\n\n')
