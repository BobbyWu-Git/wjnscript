"""Four public tokenizers. Disable added special tokens. No model weights."""
from functools import lru_cache
from pathlib import Path
import hashlib
import sys
import urllib.request

SOURCES={
 "Qwen": ("Qwen/Qwen2.5-7B-Instruct","a09a35458c702b33eeacc393d103063234e8bc28","c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539"),
 "deepseek-ai": ("deepseek-ai/DeepSeek-V3","e815299b0bcbac849fa540c768ef21845365c9eb","621ac2e32d0dba658404412318818aaa8ce8cda492e59830109d8da6b517fb41")}
NAMES=("o200k_base","cl100k_base",*SOURCES)
@lru_cache(None)
def counter(name):
    if name in SOURCES:
        from tokenizers import Tokenizer
        repo,rev,digest=SOURCES[name]
        path=Path("scratch/counters")/(name+".json")
        if not path.exists():
            path.parent.mkdir(parents=True,exist_ok=True)
            with urllib.request.urlopen(f"https://huggingface.co/{repo}/resolve/{rev}/tokenizer.json",timeout=90) as r:
                raw=r.read()
            if hashlib.sha256(raw).hexdigest()!=digest: raise ValueError(repo)
            path.write_bytes(raw)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest: raise ValueError(repo)
        tokenizer=Tokenizer.from_file(str(path))
        return lambda s:len(tokenizer.encode(s,add_special_tokens=False).ids)
    import tiktoken
    enc=tiktoken.get_encoding(name)
    return lambda s:len(enc.encode_ordinary(s))
def counts(s):
    return tuple(counter(name)(s) for name in NAMES)

if __name__=="__main__":
    from synthesize import B,source
    print(NAMES)
    for n in range(6):
        if not (B/f"source{n}.txt").exists():continue
        for record in source(n):
            h,note,*qs=record
            assert len(qs)==5 and all(len(q.split("|"))==4 for q in qs),h
            print(h, counts(note), " / ".join(q.split("|")[1] for q in qs))
