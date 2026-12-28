"""Check usable symbols and conservative alphabet sizes on the four pinned tokenizers."""
from r8_verify import *
def alphabets():
    import tiktoken
    from tokenizers import Tokenizer
    d=check()
    for row in d["examples"]:
        name=row["counter"]
        row["vocabulary"]=len(tiktoken.get_encoding(name).token_byte_values()) if name.endswith("_base") else Tokenizer.from_file(str(Path("scratch/counters")/(name+".json"))).get_vocab_size(False)
    return d
if __name__=="__main__":assert get(D/"alphabet.json")==alphabets()
