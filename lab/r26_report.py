from r26_stream import *
import subprocess
import wjnpacket
def print_stream():
    rows=[]
    for k in ('composition','challenge'):
        live26(k,False)
        p=V26/k;doc=get(p/'archive.json');v=get(p/'score.json')
        src='\n'.join(m['source'] for m in doc['records'])
        sample=V26/k/'source.txt'
        def put(path,b):
            if path.exists():assert path.read_bytes()==b
            else:path.write_bytes(b)
        put(sample,src.encode())
        def use(*args):
            return subprocess.run([sys.executable,'-B','wjncli.py',*args],capture_output=True,check=True).stdout
        path=p/'checked.wjn'
        wire=use('pack',str(sample),'--stream')
        put(path,wire)
        assert use('unpack',str(path))==src.encode()
        assert use('verify',str(path),str(sample))==b'Exact receipt.\n'
        assert wire.decode().partition('\n')[2]==stream([r['wire'] for r in doc['records']],['']*len(doc['records']),1) or wire.decode().partition('\n')[2]==wjnpacket.join_stream([r['wire'] for r in doc['records']])
        actual=ct(wire.decode());fee=ct(use('book','--stream').decode())
        rows.append(dict(k=k,sample=actual,book=fee))
        print(k,actual,fee)
    write(V26/'command.json',rows)
    text=['# Remove the gap between packets','',
          '| Astra low, independent direct read | Writer | Reader | Four counters, both | Right | Whole client | Credit equivalent | Seconds |',
          '|---|---:|---:|---|---:|---:|---:|---:|']
    for k in ('composition','challenge'):
        v=get(V26/k/'score.json');b=v['bill']
        text.append(f'| [{k}]({k}/archive.json) | {v["write"][0]} | {v["read"][0]} | {v["total"]} | {v["right"]}/40 | {b["cli"]:,} | {b["credits"]:.3f} | {b["seconds"]:.1f} |')
    text+=['',
           'The 40 combinations from R17 use 362 tokens vs ultra 1,473 and normal 1,807 on o200k. That is 75.42% below ultra and 79.97% below normal, before the book. Each method had a fresh sending and reading desk. Only the new stream was run in this round. The original two controls are unchanged. Both desks read the 684-token stream instructions. At a constant mix, 50 messages recover those 1,368 tokens compared with ultra payload alone. Including the instructions once at each desk gives 1,730 against 1,807 normal at forty messages. Model-client totals are nearly level, 45,539 vs normal 45,580. Forty-one tokens are not convincing evidence of a reliable whole-client improvement.','',
           'No observed transcription or reading error on either set. The second 40 are controlled variations, including rare combinations and numbers from zero to 999. There is no normal or ultra claim on this second set. The earlier ordinary-prose trial remains negative.','',
           '## How it works','',
           'Two characters, a decimal amount, two characters. A packet is uniquely split because a digit cannot be a role symbol. Read the first pair as action and subject, then the number, then the second pair as evidence type and predicate. Repeat immediately. A literal escape or safety sentence forces an independent line. Declared identifiers and a batch check are supported in the offline tool. Neither was charged to the original native pair because they did not use them.','',
           'The search covered 24 arrangements and 12 maximum run lengths plus 96 crosses of the best four arrangements. Selection used the original forty. The challenge source was fixed before the search and held back from selection. Full streams can use different token boundaries from separately priced signs. The challenge writer and reader each paid 118, less than the 120 for individually tokenized fields. This is possible because some adjacent two-sign endings and starts merge. It does not disprove the R25 bound under separate pricing.','',
           '## Try the actual files','',
           '    python -B wjncli.py book --stream','    python -B wjncli.py pack round11/r26/composition/source.txt --stream','    python -B wjncli.py unpack round11/r26/composition/checked.wjn','    python -B wjncli.py verify round11/r26/composition/checked.wjn round11/r26/composition/source.txt','',
           f'The complete checked practice stream costs {rows[0]["sample"][0]} tokens to read. The second checked file costs {rows[1]["sample"][0]}. The program reproduced the transmitted signs for both pages, then verified exact bytes. Added headers cost five tokens on each page. The CLI instruction text costs {rows[0]["book"][0]} per desk and describes the later checked protocol, separate from the frozen trial. The short check detects accidental changes imperfectly. Verification against a full English reply compares exact text.','',
           '[288 arrangements](grid.json) · [96 crosses](cross.json) · [Winning book](book.txt) · [Checked stream](composition/checked.wjn) · [Original reading](composition/reader.json) · [Scope of the earlier proof](../r25/RESULTS.md)']
    save(V26/'RESULTS.md','\n'.join(text))
if __name__=='__main__':print_stream()
