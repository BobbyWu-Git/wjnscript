import unittest,subprocess,sys,tempfile
from pathlib import Path
from r7_run import job,tool,view,check_config

class FileTests(unittest.TestCase):
    def test_bytes_and_lines(self):
        b="def cost():\r\n    return '茶'\r\n# note\nlast".encode()
        self.assertEqual(view(b,0,0,True),b)
        self.assertTrue(view(b,2,2).endswith("    return '茶'\r\n".encode()))
        with self.assertRaises(ValueError):view(b,0,100)
    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"demo.py"
            raw=b"def example():\r\n    return 3\r\n"
            p.write_bytes(raw)
            cmd=[sys.executable,"wjncli.py","read",str(p)]
            self.assertEqual(subprocess.check_output(cmd+["--edit"]),raw)
            self.assertIn(b"L1 def example",subprocess.check_output(cmd+["--lines","1-1"]))
            self.assertEqual(p.read_bytes(),raw)
    def test_exact_range(self):
        for n in range(15):
            d=job(32821,n)
            for raw,a,b in d["files"].values():
                self.assertTrue(view(raw.encode(),a,b).endswith("".join(raw.splitlines(True)[a-1:b]).encode()))
                self.assertIn("[batch 4]",view(raw.encode(),a,b).decode())
    def test_tool(self):
        d=job(32821,3)
        self.assertEqual(tool(d,"sum "+str(d["target"])),"counted units: "+str(sum(d["rows"])))
        self.assertIn("Unknown",tool(d,"unrecognized command"))
    def test_config(self):
        self.assertTrue(check_config("limit=42","limit",42))
        self.assertFalse(check_config("limit=42\nextra=2","limit",42))
        self.assertFalse(check_config("limit=420","limit",42))
