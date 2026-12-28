"""Optional retention for prose mixed with build logs. Does not consult a prompt or questions."""
import re,collections
from wjnfold import preview,blocks
FORMATS=("lead","sentences","files","decisions","sparse","paragraphs","changes","combined")
COMMAND=re.compile(r"^(?:\$ |tool> |run: |\[shell\] )")
NAME=re.compile(r"^(?:[-\w./]+[.][\w-]+|[A-Za-z][\w -]{1,32}):\s+\S")
OK=re.compile(r"\b(must|before|after|unless|pending|instead|valid|review|approval|supersede\w*|not|never|missing|requires?|prohibit\w*|without|only|until|except|unverified)\b",re.I)
def retain(raw,mode="combined"):
    if mode not in FORMATS:raise ValueError(mode)
    base=preview(raw)
    extra=[];seen=set()
    for j,cmd,offset,lines,kind in blocks(raw.decode("utf8","replace")):
        for k,line in enumerate(lines,1):
            s=line.strip()
            if not s or s in seen or s in base:continue
            seen.add(s)
            if len(s)>1800 or COMMAND.match(s) or s[0] in '#[]{' or s.startswith(('File "','test_','>>>','... ')):continue
            words=re.findall(r"[^\W\d_]{2,}",s)
            density=sum(map(len,words))/len(s)
            english=len(words)>=8 and density>.48
            cjk=len(re.findall(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]",s))>=10
            natural=english or cjk
            heading=bool(NAME.search(s))
            stop=s.endswith((".","!","?","。","！","？"))
            marks=len(re.findall(r"[.!?。！？](?:\s+|$)",s))
            rule=bool(OK.search(s))
            keep={"lead":natural and not line.startswith(" "),"sentences":natural and marks>=2,
                  "files":heading and natural,"decisions":rule and natural,"sparse":natural and density>.70,
                  "paragraphs":natural and stop and len(s)>100,"changes":natural and (rule or marks>=3),
                  "combined":natural and (heading or (marks>=2 and stop) or rule)}[mode]
            if keep:extra.append(f"@{j}:{k} "+s)
    return base+("\nAdditional prose in source order\n"+"\n".join(extra) if extra else "")
