import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "lab"

def setUpModule():
    here = Path.cwd()
    sys.path.append(str(LAB))
    unittest.addModuleCleanup(sys.path.remove, str(LAB))
    unittest.addModuleCleanup(os.chdir, here)
    os.chdir(LAB)

import tempfile,unittest,random,json,subprocess,sys
from wjnscript import fold as w

class FoldTests(unittest.TestCase):
    def test_roundtrips(self):
        rng=random.Random(818)
        cases=[b"", b"\x00\r\n\xff", "空行\r\n\r\n🙂\n\x00".encode(),b"no newline",b"~1~~0~ /tmp/a/b/c/ ~",
             b"$ cat f\nu\nv\n[exit 0]\n$ cat f\nu\nv\n[exit 0]\n$ cat f\nu\nw\n[exit 0]\n",
             b"$ test\n[\n  {\"a\": 1}\n]\n",b"a"*200000,b"\n"*5000,
             b"$ cat file\r\nC:\\a\\b\\c\\item\r\n",b"2026-01-01T00:00:00Z id=21 a\n"*3]
        for _ in range(1000):
            cases.append(rng.randbytes(rng.randrange(0,1200)))
        for raw in cases:
            payload=w.fold(raw)
            self.assertEqual(w.unfold(payload),raw)
            self.assertEqual(w.fold(raw),payload)
    def test_bad_payload(self):
        raw=w.fold(b"payload\n")
        for blob in [b"",raw[:-1],raw+b"x",b"X"+raw[1:],raw[:6]+bytes([raw[6]^8])+raw[7:]]:
            with self.assertRaises((ValueError,w.zlib.error)):w.unfold(blob)
    def test_structures(self):
        events=["2026-01-01T00:00:0%dZ worker=1 event=%s /tmp/demo/artifacts/run.log done"%(i,i+1) for i in range(5)]
        raw=("$ cat q\nw\n$ cat q\nz\n$ events\n"+"\n".join(events)+"\n$ rows\n"+json.dumps([{"q":1,"x":2},{"q":3,"x":4}],indent=2)+"\n[exit 0]\n").encode()
        s=w.storage(raw)[-1]
        self.assertEqual((s["tables"],s["delta_events"],s["diffs"]),(1,5,1))
        self.assertEqual(w.fetch(raw,"@2:2"),"z\n")
        self.assertIn('"q":3',w.search(raw,["3"]))
        self.assertEqual(w.unfold(w.fold(raw)),raw)
        with self.assertRaises(ValueError):w.fetch(raw,"@1:0")
        self.assertIn("×4",w.search(b"wait\n"*4,["wait"]))
    def test_cli(self):
        def cmd(*args):
            return subprocess.run([sys.executable,"-m","wjnscript",*args],capture_output=True,cwd=ROOT)
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"notes.txt";raw="test\n$ echo test\n中文\r\n".encode()
            p.write_bytes(raw)
            a=str(p)+".wjn"
            self.assertEqual(cmd("fold",p).returncode,0)
            self.assertNotEqual(cmd("fold",p).returncode,0)
            self.assertIn(b"@2",cmd("view",a).stdout)
            self.assertIn(b"@2",cmd("view",a,"--notes").stdout)
            self.assertEqual(cmd("unfold",a).stdout,raw)
            self.assertEqual(cmd("fetch",a,"@2:2").stdout,"中文\r\n".encode())
            self.assertIn(b"test",cmd("find",a,"test").stdout)
            self.assertNotEqual(cmd("unfold",a,"-o",p).returncode,0)
            self.assertEqual(p.read_bytes(),raw)
    def test_run_cost(self):
        from context_cost import run_cost
        for carry in [0,1,1000,373495]:
            d=run_cost(7000,500,background=87000,additional=0,extra=1,carry=carry)
            k=d["first_profitable_additional"]
            self.assertGreater(run_cost(7000,500,background=87000,additional=k,extra=1,carry=carry)["saved"],0)
            if k:self.assertLessEqual(run_cost(7000,500,background=87000,additional=k-1,extra=1,carry=carry)["saved"],0)
        self.assertIsNone(run_cost(2,3,background=10,additional=1,extra=0,carry=9)["first_profitable_additional"])
    def test_frozen_and_unseen(self):
        from context_stress import history
        from wjnscript.notes import retain
        for i in range(1,11):
            data=history(i).encode()
            self.assertEqual(w.unfold(w.fold(data)),data)
            self.assertTrue(retain(data).startswith(w.preview(data)))
    def test_workloads(self):
        for p in Path("context3/raw").glob("*.txt"):
            b=p.read_bytes()
            self.assertEqual(w.unfold(w.fold(b)),b)
            for mode in w.MODES:
                self.assertTrue(w.preview(b,mode))
