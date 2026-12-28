import tiktoken
encs = [tiktoken.get_encoding(x) for x in ("o200k_base", "cl100k_base")]

for mark in ("@", "#", "!", "[", "%", "^"):
    print("header",mark,*[len(e.encode(mark+" Bay boats crew dock\nG b e=a")) for e in encs])
for mark in ("=", "!=", "<=", ">=", "==", "≤", "≥", "≠", ":", " ", ",", "|", "\n", ";"):
    print("atom",ascii(mark),*[len(e.encode("b"+mark+"c b"+mark+"7")) for e in encs])
for tag in "GFLSREQAgflsreqa":
    print("role",tag,*[len(e.encode(tag+" a b=c")) for e in encs])
