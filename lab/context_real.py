"""Create actual offline traces using only a fixed driver and Python's standard library.
Synthetic notes are always data. Neither questions nor suggested commands reach the driver.
"""
import subprocess,sys,time,json,pathlib,re,hashlib,os,random
from context_unseen_gen import B
from counters import counts

# Functions, inputs and expected outputs are chosen here, never by the scenario writer.
EXERCISES=[
("textwrap",'textwrap.fill("round "+str(n)+" "+("paper cover "*(1+n%8)),width=18+n%13)'),
("csv",'next(csv.reader([str(n)+",\\"blue, glaze\\","+str(n*7%83)]))'),
("calendar",'calendar.monthrange(1999+n%27,n%12+1)'),
("statistics",'statistics.median([n, n//3, (n+5)%31, n%9, n//4])'),
("graphlib",'tuple(graphlib.TopologicalSorter({"gallery":["base"],"base":["shelf"+str(n%9)]}).static_order())'),
("heapq",'heapq.nsmallest(4,[(n*j+5)%67 for j in range(15)])'),
("difflib",'round(difflib.SequenceMatcher(None, "draft"+str(n),"draft"+str(n+1)).ratio(),4)'),
("fractions",'str(fractions.Fraction(n+5,1+n%60))'),
("colorsys",'[round(v,4) for v in colorsys.hsv_to_rgb((n%360)/360,.72,.91)]'),
("bisect",'bisect.bisect_right([2,9,12,12,35,77],n%86)')]
DRIVER=r'''import inspect,sys,ast,pathlib,json,hashlib,re,subprocess,difflib
from worker import run, reference
import MODULE
from pathlib import Path
mode=sys.argv[1]
if mode=="source":
    print(re.sub(r"[\w.+-]+@[\w.-]+\.\w+","[public contact omitted]",inspect.getsource(MODULE)))
elif mode=="symbols":
    tree=ast.parse(inspect.getsource(MODULE))
    for node in ast.walk(tree):
        if isinstance(node,(ast.FunctionDef,ast.ClassDef)):
            print("%5d-%-5d %-15s %s"%(node.lineno,node.end_lineno,type(node).__name__,node.name))
elif mode=="read":
    print(Path(sys.argv[2]).read_text(encoding='utf8'))
elif mode=="diff":
    print("".join(difflib.unified_diff(Path("before.txt").read_text().splitlines(True),Path("worker.py").read_text().splitlines(True),"before","after")))
elif mode=="compare":
    for n in range(COUNT):
        v=run(n)
        print(json.dumps(dict(index=n,sample=v,agrees=v==reference(n),report="build/MODULE/samples/batch_%03d.json"%n)))
elif mode=="index":
    for p in sorted(Path("build").rglob("*")):
        if p.is_file():print(p.as_posix(),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()[:12])
elif mode=="write":
    root=Path("build/MODULE/samples")
    root.mkdir(exist_ok=True,parents=True)
    for n in range(COUNT):
        (root/("batch_%03d.json"%n)).write_text(json.dumps(run(n)))
    print(COUNT,"samples written")
elif mode=="audit":
    k=int(sys.argv[2])
    rows=json.loads(Path("history.json").read_text(encoding="utf8"))
    event=rows[k]
    depth=8+(k*31+SEED)%127
    for i in range(depth):
        print("audit %03d input=%03d match=%s"%(i,(i*29+k)%COUNT,run(i)==reference(i)))
        if i==depth*2//3:print(event["file"]+": "+event["text"])
    print("audit end",k)
elif mode=="note":
    item=json.loads(Path("history.json").read_text(encoding="utf8"))[int(sys.argv[2])]
    print(item["file"]+": "+item["text"])
elif mode=="focus":
    print("value",repr(run(PROBE)),"oracle",repr(reference(PROBE)))
    if run(PROBE)!=reference(PROBE):sys.exit(1)
'''
TEST='''from worker import run,reference
import unittest
class Examples(unittest.TestCase):pass
def example(n):
    def test(self):self.assertEqual(run(n),reference(n))
    return test
for n in range(COUNT):
    setattr(Examples,"test_MODULE_sample_%04d"%n,example(n))
'''
def parse_answers(i):
    d=json.loads((B/"original"/f"{i:02}.json").read_text())
    s=d["answer"]
    return json.loads(s[s.index("{"):s.rindex("}")+1])
def run(i,doc):
    m,expr=EXERCISES[i-1]
    count=[192,215,246,177,271,227,157,212,284,305][i-1]
    probe=12+i*7
    path=pathlib.Path("scratch/real-runs")/f"{i:02}"
    path.mkdir(exist_ok=True)
    def save(name,text):
        (path/name).write_bytes(text.encode())
    assert len(doc["records"])==12
    save("history.json",json.dumps(doc["records"]))
    expand=lambda s:s.replace("MODULE",m).replace("COUNT",str(count)).replace("SEED",str(i*13)).replace("PROBE",str(probe))
    fix=f"import {m}\n\ndef reference(n):\n    return {expr}\n\ndef run(n):\n    return reference(n)\n"
    before=fix.replace("return reference(n)",f"return reference(n + 1 if n == {probe} else n)")
    if i>3:before=fix.replace("return reference(n)",f"return None if n == {probe} else reference(n)")
    save("worker.py",before);save("before.txt",before);save("driver.py",expand(DRIVER));save("test_cases.py",expand(TEST))
    lines=["# Work order",doc["brief"],"Records appear in arrival order. The local sample harness is a separate engineering check. A green harness alone never authorizes an operational change.",""]
    trace=[]
    def command(*args,red=False):
        if args[0]=="test":argv=["-m","unittest","-v","test_cases"]
        else:argv=["driver.py",*map(str,args)]
        start=time.monotonic()
        p=subprocess.run([sys.executable,"-B","-E","-X","utf8",*argv],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,cwd=path,timeout=45)
        duration=round(time.monotonic()-start,4)
        output=p.stdout.decode("utf8").replace("\r\n","\n")
        # Normalize only local absolute paths. No external workspace mentioned.
        output=output.replace(str(path.resolve()),"/work/"+m).replace(str(pathlib.Path(sys.base_prefix)),"/python")
        if re.search(r"(?i)(?<![a-z])[a-z]:[\\/]|/users/|/home/",output):raise ValueError((i,args,"unexpected local path"))
        if p.returncode!=int(red):raise ValueError((i,args,p.returncode,output[-200:]))
        cmd="python "+" ".join(argv)
        marker=["$ ","$ ","tool> ","$ ","[shell] ","$ ","$ ","run: ","$ ","$ "][i-1]
        lines.extend([marker+cmd,output.rstrip("\n"),f"[exit {p.returncode}]",""])
        trace.append(dict(command=cmd,status=p.returncode,seconds=duration,stdout_sha256=hashlib.sha256(output.encode()).hexdigest()))
    def note(k):
        command("audit" if (k+i)%3==0 or k in (2,7,10) else "note",k)
    note(0);command("read","worker.py");note(1)
    command("symbols");note(2)
    command("source");note(3)
    command("test",red=True);note(4)
    command("focus",red=True);note(5)
    command("compare");note(6)
    command("write");command("index");note(7)
    change="correct the single offset" if i<=3 else "restore the single missing result"
    lines.extend(["Agent: "+change+" in the sample adapter. Recheck against the independent expression.",""])
    save("worker.py",fix)
    command("diff");note(8)
    command("read","worker.py");command("focus")
    command("compare");note(9)
    command("test");note(10)
    command("write");command("index");note(11)
    lines.append("Agent: local checks complete. Operational decision pending.")
    raw="\n".join(lines)
    return raw,trace
if __name__=="__main__":
    for i in range(1,11):
        target=B/"raw"/f"{i:02}.txt"
        if target.exists():continue
        if not (B/"original"/f"{i:02}.json").exists():continue
        doc=parse_answers(i)
        t,trace=run(i,doc)
        tok=counts(t);print(i,tok,len(trace),flush=True)
        if min(tok)<30000 or max(tok)>100000:raise ValueError("outside size target")
        target.write_bytes(t.encode())
        (B/"evidence"/f"{i:02}.json").write_text(json.dumps(trace,indent=1)+"\n")
