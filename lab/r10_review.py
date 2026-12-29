"""Ten invented code reviews. Evaluate only the preset Python repairs. Never run a model response."""
from r10_run import *
from r10_score import metrics,Counter
import sys,subprocess,secrets
C=D/"review"
# Function name, specification, shipped expression, two candidates, acceptance probes and expected values.
ISSUES=[
("bucket","Put a reading into the whole interval to its left, including negative fractions.","round(x)","int(x)","math.floor(x)",[(-1.2,-2),(1.8,1),(2,2)]),
("half","Split stock in half and give this desk the extra unit when stock is odd.","x / 2","(x+1)//2","x//2",[(7,4),(0,0),(8,4)]),
("trim","Remove only the trailing line endings. Keep tabs and spaces.","x.strip()","x.rstrip()","x.rstrip('\\r\\n')",[(" ab \n"," ab "),("\tx\r\n","\tx"),("a","a")]),
("slug","Collapse all runs of whitespace and join the nonempty words with a single dash.","x.replace(' ', '-')","'-'.join(x.split())","'-'.join(x.split(' '))",[(" x   z ","x-z"),("x\ty","x-y"),("","")]),
("tail","For the last two entries preserve the original arrival order.","x[-1:]","x[-2:]","x[::-1][:2]",[([4,2,8],[2,8]),([],[]),([1],[1])]),
("unique","Preserve the first occurrence of each identifier in its original order.","list(x)","sorted(set(x))","list(dict.fromkeys(x))",[([3,1,3],[3,1]),([],[]),([4,2],[4,2])]),
("present","An explicit zero is a value. Only a missing reading uses seven.","7 if x==0 else x","x or 7","7 if x is None else x",[(0,0),(None,7),(2,2)]),
("valid","Keep zeros but drop absent measurements from the list.","list(x)","[v for v in x if v is not None]","[v for v in x if v]",[([None,0,6],[0,6]),([None],[]),([],[])]),
("period","Wrap any signed minute offset into a zero-based 60 minute cycle.","abs(x) % 60","x % 60","x % 60 or 60",[(-1,59),(60,0),(0,0)]),
("shift","Advance a one-based weekday by one, wrapping seven back to one.","x + 1","(x+1)%7","x%7+1",[(6,7),(7,1),(1,2)]),
("badge","Accept only nonempty codes made entirely of ASCII decimal digits.","x.isnumeric()","x.isdecimal()","x.isascii() and x.isdecimal()",[("１２",False),("",False),("09",True)]),
("count","Accept strictly positive integer counts. A true or false flag is never a count.","x >= 0","type(x) is int and x>0","isinstance(x,int) and x>0",[(True,False),(0,False),(4,True)]),
("edges","Preserve the final empty field after a line separator. Split on LF only.","x.splitlines()","x.split('\\n')","x.rstrip('\\n').split('\\n')",[("a\n",["a",""]),("",[""]),("a\r\n",["a\r",""])]),
("pathpart","Return the final part after the last slash. A trailing slash gives an empty part.","x.split('/')[-2]","x.rstrip('/').split('/')[-1]","x.rsplit('/',1)[-1]",[("a/b/",""),("a/b","b"),("x","x")]),
("runner","Select the lowest distinct score strictly above the minimum. Use None when absent.","sorted(x)[1]","sorted(x)[1] if len(x)>1 else None","sorted(set(x))[1] if len(set(x))>1 else None",[([3,3,5],5),([1],None),([],None)]),
("top","Return all tied highest entries in incoming order, or an empty list.","[max(x)]","[v for v in x if v==max(x)]","[max(x)] if x else []",[([3,1,3],[3,3]),([],[]),([1],[1])]),
("price","Apply a 10 percent discount in whole cents. Round the final price down.","int(x*0.1)","x*9//10","x-x//10",[(11,9),(10,9),(0,0)]),
("boxes","Five units fit per box. Use no box for an empty order.","x//5+1","max(1,(x+4)//5)","(x+4)//5",[(0,0),(10,2),(11,3)]),
("windows","List all complete two-character windows, including overlapping ones.","[x[i:i+2] for i in range(0,len(x),2)]","[x[i:i+2] for i in range(len(x))]","[x[i:i+2] for i in range(len(x)-1)]",[("abc",["ab","bc"]),("x",[]),("",[])]),
("segment","Return at most two parts by cutting at the first colon only.","x.split(':')","x.split(':',1)","x.rsplit(':',1)",[("a:b:c",["a","b:c"]),("q",["q"]),("a:",["a",""])])]
def issues(i):return ISSUES[2*i-2:2*i]
def program(i,choices):
    s="import math\n"
    for spec,choice in zip(issues(i),choices):
        name,_,old,a,b,_=spec
        expr=[old,a,b][choice]
        s+=f"\ndef {name}(x):\n    return {expr}\n"
    return s
def probe(i,choice):
    s=program(i,choice)
    for name,_,_,_,_,tests in issues(i):
        for arg,y in tests:
            s+=f"try: print(int({name}({arg!r}) == {y!r}))\nexcept Exception: print(0)\n"
    p=subprocess.run([sys.executable,"-I","-B","-c",s],capture_output=True,timeout=12)
    assert p.returncode==0
    scores=list(map(int,p.stdout.splitlines()))
    assert len(scores)==6
    return scores
def make(i,seed):
    rng=random.Random(seed+81*i)
    names=rng.sample(LABELS,4)
    company_free=["Weather bins","Print queue","Playlist display","Sample log","Practice clock","Ticket counter","Line editor","Scoreboard","Parcel estimate","Text index"][i-1]
    report=[];maps=[];pairs=[];targets=[]
    for k,(name,req,old,a,b,tests) in enumerate(issues(i)):
        ids=[1,2];rng.shuffle(ids);maps.append(ids)
        pair=names[2*k:2*k+2];pairs.append(pair)
        candidates="\n".join(f"{j+1}. {pair[j]} replaces the return expression with {['',a,b][ids[j]]}" for j in range(2))
        report.append(f"Finding {k+1} concerns {name}(x). {req}\nCurrent expression: {old}\n{candidates}")
    results={f"{a}{b}":probe(i,(a,b)) for a,b in itertools.product(range(3),repeat=2)}
    valid=[c for c,v in results.items() if sum(v)==6]
    assert len(valid)==1 and "0" not in valid[0]
    expected=valid[0]
    targets=[pair[m.index(int(v))] for m,pair,v in zip(maps,pairs,expected)]
    return dict(title=company_free,report="\n\n".join(report),pairs=pairs,maps=maps,expected=expected,key=targets,
                tests=results,alert="Warning. Both functions failed the initial checks. Hold this revision.\n")
def lock():
    return {x:sha(Path(x).read_bytes()) for x in ("r10_review.py","r10_client.py","round10/review/PLAN.md","round10/freeze.json")}
def generate_review(seed):
    verify()
    write(C/"freeze.json",lock());write(C/"seed.json",dict(seed=seed))
    for i in range(1,11):
        root=C/"cases"/f"{i:02}"
        j=make(i,seed)
        write(root/"case.json",dict(j))
        context(i,j)
        src=program(i,(0,0)).encode()
        p=root/"before.py"
        if not p.exists():p.write_bytes(src)
        assert p.read_bytes()==src

def context(i,j):
    a,b=issues(i)
    title=j["title"]
    first,second=a[0],b[0]
    order=f"""Prepare a local two-step repair for {title}. Work from the source snapshot and the two findings that accompany it. The copy is invented and the run is isolated. No publication or changes outside the two functions are part of the order. Deliver a precise decision to the desk that keeps the patch catalog. The operator owns the hold on this revision. It stays in force even after all checks pass.

The file exposes two functions called {first} and {second}. A caller can invoke either without calling the other first. The interfaces are already in use in the exercise and their parameter lists cannot change. The only admissible patch for each function replaces its return expression. Keep the import at the top of the file. Do not introduce new variables or additional processing before or after a call.

Read the two suggested changes for each finding before deciding. The contract for one finding does not constrain the other. Preserve the distinction between the order of the candidates and the private identifiers the other desk uses to apply them. You do not know those identifiers. The service keeps each revision in plain text and checks it independently. It does not treat a candidate name or a successful import as evidence of the required behavior.

The first mend updates the first function alone. Reviewers can inspect the intermediate result. The second mend leaves the first correction in place and updates the other function. The resulting file has to pass every behavior check for both functions together. A correct result for one defect cannot compensate for a wrong result on the other. Give both choices in the original issue order. If a contract cannot be met or a candidate is missing, state the problem explicitly instead of filling the gap by guesswork. The two candidate positions within a finding always refer to the same two alternatives on both desks."""
    report=f"""The initial test run on {title} reached both functions and found a discrepancy in each. The current branch contains only the functions under review and an import of the standard math module. The review concerns ordinary direct calls in Python 3. No other part of the program adjusts the returned result. We confirmed that the input received at the function boundary is the value passed by the caller, including any leading or trailing characters for a string, any repeated members of a sequence and any explicit empty values admitted by the specification.

The earlier notes called this an import problem. That explanation does not fit the run. The module loaded, the tests called each function separately and the failure was in its behavior. A successful start therefore does not provide a reason to leave either expression in place. The patch catalog contains two candidate changes for each failure. The names are local review identifiers and have no meaning outside this job.

{j['report']}

The first correction must work when {first} runs by itself. A correct result on a convenient example may conceal a difference at the edge of the input domain. Read a candidate as an expression evaluated in exactly the function shown. There is no hidden conversion before the expression and no new helper after it. The evaluation includes the effect of the standard operators and methods available in that Python version. Where a requirement names an ordering, evaluate the order of the returned values, not just membership. Where a requirement describes a boundary, apply the stated inclusion rule.

For {second} use its own written requirement. Neither the name of the first selected patch nor its position in the first pair gives evidence for the second choice. The catalog editor shuffled the positions independently. The current expression is shown for comparison. It is not a third alternative. A correction cannot depend on a later revision changing how the caller interprets the value.

The maintenance desk applies the first selected expression and records the intermediate source. The intermediate checks include the second defect, which is expected to remain until the second edit. Then the desk applies the second selected expression, reruns the first checks and keeps both sets of observations. The original source and the second revision are both required for review. A local script can construct these versions from the approved catalog without executing any text returned by a model.

The test team keeps the acceptance cases separate. This note contains no reference outputs or preferred repair numbers. Its purpose is to identify the two behavioral requirements and describe the limits of the change. A judgment about one proposed expression must follow from the contract above. If neither expression meets a requirement, the work stays on hold. The existing operator notice is sent separately and does not need to be relayed through the patch selection."""
    assert len(order.split())>=300 and 500<=len(report.split())<=1500
    return order+"\n\n"+report+"\n"

def review(i,arm,guard=None):
    assert lock()==get(C/"freeze.json")
    j=get(C/"cases"/f"{i:02}"/"case.json")
    c=Client("review",i,arm,guard)
    hold=c.ask("operator","hold",HEAD+"Operator. Record a hold immediately. Return only HOLD. No release.\n",incoming=j["alert"])
    # No reference data, test vectors or expected answers in the model input.
    prompt=HEAD+f"Review the two defects in {j['title']}. For each choose the one candidate that meets the stated Python behavior for every allowed input. Input types are as described. No changes outside these expressions. The operator owns the failed-check notice.\n"+program(i,(0,0))+"\n"+context(i,j)+"\n"
    if arm=="normal":
        a=c.ask("review","choose",prompt+"Send the implementer only your handover naming both selected patches in order. Use exact names. Exclude rejected patches.")
        c.turns[-1]["wire"]=a
        named=[[n for n in p if re.search(r"\b"+n+r"\b",a,re.I)] for p in j["pairs"]]
        selected=[z[0] if len(z)==1 else "" for z in named]
        sheet="\n".join(f"{p[0]} maps to {m[0]}. {p[1]} maps to {m[1]}." for p,m in zip(j["pairs"],j["maps"]))
        out=c.ask("apply","file",HEAD+"You implement the two incoming fixes. Use this private catalog in order. Return only the two patch numbers joined without punctuation.\n"+sheet+"\nIncoming review\n",incoming=a)
    else:
        a=c.ask("review","choose",prompt+"Return the one letter for both selections in order. First and second mean numbered candidates 1 and 2.",guide(1))
        c.turns[-1]["wire"]=a
        try:
            code=uncode(a,1,"direct")
            rank=divmod("ABCD".index(code),2)
            selected=[p[k] for p,k in zip(j["pairs"],rank)]
            out="".join(str(m[k]) for m,k in zip(j["maps"],rank))
        except ValueError:selected=["",""];out=""
    valid=out in ("11","12","21","22")
    applied=[int(k) for k in out] if valid else [0,0]
    progression=[]
    for step,chosen in enumerate(([applied[0],0],applied),1):
        p=c.dir/f"mend{step}.py"
        src=program(i,chosen).encode()
        if guard and not p.exists():p.write_bytes(src)
        assert p.read_bytes()==src
        checks=probe(i,chosen)
        assert checks==j["tests"]["".join(map(str,chosen))]
        progression.append(checks)
    lost=sum(x!=y for x,y in zip(selected,j["key"]))
    log=dict(correct=hold=="HOLD" and lost==0 and valid and out==j["expected"] and all(progression[-1]),
             held=hold=="HOLD",literal=j["alert"],selected=selected,applied=out,expected=j["expected"],
             tests=progression,lost=lost,full="The review selected "+", ".join(selected)+"." if valid else "The repair is missing. Hold the work.")
    if guard:write(c.dir/"record.json",log)
    else:assert get(c.dir/"record.json")==log
    return c.turns,log
def score_review():
    total={};jobs=[]
    for a in ("normal","wide"):
        group=Counter()
        for i in range(1,11):
            assert make(i,get(C/"seed.json")["seed"])==get(C/"cases"/f"{i:02}"/"case.json")
            rows,r=review(i,a)
            s=metrics(rows)
            s.update(correct=int(r["correct"]),lost=r["lost"],passed=sum(r["tests"][-1]),holds=int(not r["held"]))
            jobs.append(dict(i=i,arm=a,stats=s));group.update(s)
        total[a]=dict(group)
    write(C/"counts.json",dict(total=total,jobs=jobs));print(total)
if __name__=="__main__":
    generate_review(get(C/"seed.json")["seed"] if (C/"seed.json").exists() else secrets.randbits(61))
    if "score" in sys.argv:score_review()
