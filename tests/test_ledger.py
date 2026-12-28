from tests.test_focus import CAUTIONS
from wjnscript.ledger import render
import unittest,tempfile,sys,subprocess
from pathlib import Path

class LedgerTests(unittest.TestCase):
    def test_guards(self):
        self.assertEqual(len(CAUTIONS),40)
        rows=[]
        for i in range(12):
            for s in CAUTIONS:
                rows.extend(["tick 1024"]*4+[s])
        view=render("\n".join(rows)).splitlines()
        for s in CAUTIONS:self.assertEqual(view.count(s),12,s)
    def test_distinct_boundary(self):
        items=["$ list"]+["entry 72 ready"]*100+["New destination is Indigo"]+["entry 38 ready"]*200
        view=render("\n".join(items))
        self.assertIn("SHORTENED",view)
        self.assertIn("New destination is Indigo",view)
        self.assertNotIn("entry 38 ready",view)
    def test_known_risk(self):
        data="reading 3\n"*60+"reading 99\n"+"reading 3\n"*60
        self.assertNotIn("reading 99",render(data))
        self.assertEqual(render(data),render("reading 3\n"*121))
        self.assertIn("Numbers and IDs",render(data))
    def test_nonrepetitive(self):
        original="one\ntwo\nthree\n"
        self.assertTrue(render(original).endswith(original))
    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"demo.txt"
            b=(Path(__file__).resolve().parents[1]/"examples/mosaic.log.txt").read_bytes()
            p.write_bytes(b)
            v=subprocess.check_output([sys.executable,"-m","wjnscript","ledger",str(p)])
            self.assertEqual(v,("Full text: "+str(p)+"\n"+render(b.decode())).encode())
            self.assertEqual(p.read_bytes(),b)
