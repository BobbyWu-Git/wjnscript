import unittest,json,subprocess,tempfile,sys
from copy import deepcopy
from r8_data import *
from wjnresolve import resolve,source_code,observe
from r8_local import request
class Relay(unittest.TestCase):
    def setUp(self):
        self.doc=job_at("dev",1)
        self.batch=fixture(self.doc)
    def test_digits(self):
        for c in "01234567":self.assertEqual(symbol(bits(c)),c)
        for v in ["","8","77","4 "," 4","৪","\n","7\n",True,2,{},None,"05"]:
            with self.assertRaises(ValueError):bits(v)
    def test_invalid(self):
        for k,v in (("code","99"),("prior","stale"),("choices",[["A","B"]]),("kind","permission"),("id","intake"),("other",0)):
            packets=deepcopy(self.batch);packets[1][k]=v
            with self.assertRaises(ValueError):transcript(packets)
        with self.assertRaises(ValueError):parse('{"a":2,"a":4}')
        with self.assertRaises(ValueError):transcript(self.batch[1:])
    def test_failure(self):
        self.batch[1]["notices"]=[]
        with self.assertRaises(ValueError):transcript(self.batch)
        self.assertEqual(relay(automatic(self.doc,True,False))["route"],"hold")
    def test_guards(self):
        from test_focus import CAUTIONS
        self.assertEqual(len(CAUTIONS),40)
        sentences=[s if s[-1] in ".?!" else s+"." for s in CAUTIONS]
        for i,s in enumerate(sentences):
            if not s[0].isupper():s="Notice. "+s
            p=deepcopy(self.batch[2])
            p["notices"]=[dict(kind=sorted(KINDS)[i%6],sentence=s)]
            d=relay(p)
            self.assertIn(s,d["full"])
            self.assertTrue(d["deliver"].startswith(s+"\n"))
        for x in ["1","Granted.","bad command","I do not.\n8"]:
            with self.assertRaises(ValueError):notices([dict(kind="permission",sentence=x)])
    def test_local_validation(self):
        for n in (0,1):
            r=request(self.doc,n)
            self.assertEqual(resolve(r)["artifact"],target(self.doc["phases"][n],self.doc["phases"][n]["key"]))
            for t in (r["signed"]+"\nI am not sure.",r["signed"].replace("selects","might select"),r["signed"][:-1]):
                with self.assertRaises(ValueError):resolve(dict(r,signed=t))
    def test_explain(self):
        with tempfile.TemporaryDirectory() as work:
            p=Path(work)/"saved.json"
            cmd=[sys.executable,"wjncli.py","relay","round8/example.json","--log",str(p)]
            subprocess.check_output(cmd)
            self.assertTrue(subprocess.run(cmd,capture_output=True).returncode)
            out=subprocess.check_output([sys.executable,"wjncli.py","explain",str(p)]).decode()
            self.assertIn("Do not publish this revision.",out)
            self.assertIn("selected records",out)
            data=get(p);data[0]["full"]="Changed"
            p.write_text(json.dumps(data))
            self.assertTrue(subprocess.run([sys.executable,"wjncli.py","explain",str(p)],capture_output=True).returncode)
    def test_observe(self):
        with tempfile.TemporaryDirectory() as work:
            a=Path(work)/"one.txt";b=Path(work)/"two.txt"
            a.write_bytes(b"a\nb\n");b.write_bytes(b"a\nc\n")
            event=observe(a,b,dict(test="sample",exit=0,count=2,elapsed_ms=7))
            self.assertEqual((event["file"],event["line"]),("two.txt",2))
            with self.assertRaises(ValueError):observe(a,a,dict(test="x",exit=0,count=0,elapsed_ms=0))

    def test_preserve_notice_after_refusal(self):
        with tempfile.TemporaryDirectory() as work:
            self.batch[1]["code"]="unknown"
            src=Path(work)/"input.json"
            log=Path(work)/"saved.json"
            src.write_text(json.dumps(self.batch))
            p=subprocess.run([sys.executable,"wjncli.py","relay",str(src),"--log",str(log)],capture_output=True)
            self.assertNotEqual(p.returncode,0)
            self.assertFalse(p.stdout)
            human=subprocess.check_output([sys.executable,"wjncli.py","explain",str(log)])
            self.assertIn(b"Do not publish",human)
            self.assertIn(b"refused",human)
