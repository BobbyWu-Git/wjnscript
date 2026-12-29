import unittest,copy,tempfile,contextlib
from wjnbundle import *
from r9_data import get,base
class Bundle(unittest.TestCase):
    def setUp(self):
        self.e=get(base("dev",2)/"open.json")["events"]
    def test_times(self):
        for t in [1,4,5,6,1000]:
            self.e[1]["at"]=t
            got=list(schedule(self.e,closed=False))
            self.assertEqual(list(schedule(self.e))[-1][1],t)
            self.assertEqual([x[1] for x in got],[t] if t<=5 else [5,t+5])
        self.assertEqual([x[1] for x in schedule(self.e,separate=True)],[0,1000])
        self.e[1]["at"]=-1
        with self.assertRaises(ValueError):list(schedule(self.e))
    def test_every_notice(self):
        for kind in "warning permission prohibition irreversible human doubt".split():
            key="Please check the revision."
            self.e[0]["notices"]=[dict(kind=kind,sentence=key)]
            result=list(schedule(self.e))
            self.assertEqual(result[0],("hold",0,[0],key+"\n"))
            self.assertEqual(result[1],("review",0,[0],""))
            self.assertIn(key,receipt(self.e,["A","C"])["alerts"][0])
    def test_early_return(self):
        def events():
            yield get(base("dev",1)/"open.json")["events"][0]
            raise AssertionError("read ahead")
        self.assertEqual(next(schedule(events()))[0],"hold")
    def test_missing(self):
        r=receipt(self.e,[])
        self.assertIn("missing",r["next"])
        for code in ["","Q","AB"," A","A\n",1,"publish",[]]:
            with self.assertRaises(ValueError):receipt(self.e,[code])
        with self.assertRaises(ValueError):receipt(self.e,["A","B"])
        self.e[1]["pairs"][0][0]=self.e[1]["pairs"][0][1]
        with self.assertRaises(ValueError):receipt(self.e,[])
    def test_book(self):
        for n in (1,2):
            sheets=[e["pairs"] for e in self.e[:n]]
            self.assertEqual(len({tuple(decode(sheets,c)[0]) for c in book(n)}),4**n)
    def test_report(self):
        for key,x in [("us",-1),("count",True),("file","../bad.csv"),("exit",1),("changes",[])]:
            with self.assertRaises(ValueError):report(dict(self.e[0]["stats"],**{key:x}))
        self.e[0]["stats"]["changes"][0]["row"]=99
        with self.assertRaises(ValueError):receipt(self.e,[])
    def test_table(self):
        a="item,units\nA,3\nB,7\n"
        b=a.replace("A,3","A,5")
        self.assertEqual(check(a,b,12)["exit"],0)
        self.assertEqual(check(a,b,11)["exit"],1)
        for v in [a,b+"A,0\n",b.replace("B","C"),b.replace("7","-4")]:
            with self.assertRaises(ValueError):check(a,v,12)
    def test_cli(self):
        with tempfile.TemporaryDirectory() as s,contextlib.redirect_stdout(io.StringIO()) as output,contextlib.redirect_stderr(io.StringIO()):
            log=s+"/summary.json"
            args=[str(base("dev",1)/"open.json"),"--log",log]
            self.assertEqual(cli(args),0)
            self.assertIn("Warning.",output.getvalue())
            self.assertEqual(cli(args),1)
            self.assertEqual(cli([log,"--section","2"]),0)
            self.assertIn("microseconds",output.getvalue())
            self.assertEqual(cli([log,"--section","0"]),1)
