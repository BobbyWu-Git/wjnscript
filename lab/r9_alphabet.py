"""Exhaust all ordinary one-token Unicode strings. No model weights."""
from counters import NAMES,counts,counter
from pathlib import Path
import json,tiktoken,hashlib
from tokenizers import Tokenizer
OUT=Path('round9/finite')
def run():
    OUT.mkdir(exist_ok=True)
    allsets=[];encoders=[];inventory=[]
    for name in NAMES:
        counter(name)
        if name in NAMES[:2]:
            enc=tiktoken.get_encoding(name)
            raw=[(idx,enc.decode_single_token_bytes(idx)) for idx in range(enc.n_vocab) if idx not in enc._special_tokens.values() and idx in set_range[name]]
            encode=lambda s,e=enc:e.encode_ordinary(s)
            normal=len(raw);special=len(enc._special_tokens)
        else:
            p=Path('scratch/counters')/(name+'.json')
            d=json.loads(p.read_bytes())
            hf=Tokenizer.from_file(str(p))
            assert d['decoder']['type']=='ByteLevel'
            base=list(range(33,127))+list(range(161,173))+list(range(174,256))
            inv={chr(x):x for x in base}
            inv.update({chr(256+i):x for i,x in enumerate(v for v in range(256) if v not in base)})
            flagged={r["id"] for r in d["added_tokens"] if r["special"]}
            raw=[(i,bytes(inv[x] for x in tok)) for tok,i in d["model"]["vocab"].items() if i not in flagged]
            special=sum(x["special"] for x in d['added_tokens'])
            raw.extend((x["id"],x["content"].encode()) for x in d['added_tokens'] if not x["special"] and x["content"] not in d["model"]["vocab"])
            normal=len(raw)
            encode=lambda s,e=hf:e.encode(s,add_special_tokens=False).ids
        clean={}
        for i,b in raw:
            try:s=b.decode("utf8")
            except UnicodeDecodeError:continue
            if s and encode(s)==[i]:clean[s]=i
        inventory.append(dict(name=name,ordinary=normal,special=special,roundtrip=len(clean)))
        allsets.append(clean);encoders.append(encode)
    # o200k and cl100k never normalize. DeepSeek has identity normalization.
    # Test Qwen by actual encoding too, for any aliases produced by NFC.
    strict=set.intersection(*(set(s) for s in allsets))
    seed=set(allsets[0])&set(allsets[1])
    shared=sorted(s for s in seed if len(encoders[2](s))==len(encoders[3](s))==1)
    assert strict<=set(shared)
    assert all(s in allsets[3] for s in shared)
    buf=bytearray()
    for s in shared:
        ids=[e(s)[0] for e in encoders]
        assert counts(s)==(1,1,1,1)
        buf.extend((json.dumps([s,*ids],ensure_ascii=True,separators=(',',':'))+'\n').encode())
    (OUT/'alphabet.jsonl').write_bytes(buf)
    data=dict(inventory=inventory,ordinary=len(shared),canonical=len(strict),nfc_aliases=len(shared)-len(strict),
              canonical_visible=sum(s.isprintable() and s==s.strip() for s in strict),
              bits=len(strict).bit_length()-1,sha256=hashlib.sha256(buf).hexdigest())
    (OUT/'alphabet.json').write_text(json.dumps(data,indent=2)+'\n',encoding='ascii',newline='\n')
    print(data)
if __name__=="__main__":
    set_range={n:set(tiktoken.get_encoding(n)._mergeable_ranks.values()) for n in NAMES[:2]}
    run()
