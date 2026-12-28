import os
from pathlib import Path
import sys
import unittest

from tests.test_focus import CAUTIONS
from wjnscript.audit import TOKEN, render

LAB = Path(__file__).resolve().parents[1] / "lab"


def setUpModule():
    here = Path.cwd()
    sys.path.append(str(LAB))
    unittest.addModuleCleanup(sys.path.remove, str(LAB))
    unittest.addModuleCleanup(os.chdir, here)
    os.chdir(LAB)


class Audit(unittest.TestCase):
    def test_kiln(self):
        from r5b_read import history
        raw=history(1)
        self.assertEqual(raw.count("N31,max_bottom_mm=7.3"),1)
        alt=raw.replace("N31,max_bottom_mm=7.3","N31,max_bottom_mm=7.9")
        self.assertNotEqual(render(raw),render(alt))
        self.assertIn("N31,max_bottom_mm=7.3",render(raw))
        self.assertIn("FULL NAC-236 | 09:55",render(history(8)))
    def test_every_occurrence(self):
        x="\n".join(f"r{i} | 2026-02-01 | ready | Hal | {3+i%5}" for i in range(600))
        stats={}
        view=render(x,"",stats)
        self.assertEqual(stats["probes"],len(TOKEN.findall(x)))
        self.assertGreater(stats["hidden"],0)
        self.assertEqual(stats["hidden"],stats["named"])
        for t in ("time ","word ","number ","state ","omitted:"):self.assertIn(t,view)
    def test_warning_flood(self):
        self.assertEqual(len(CAUTIONS),40)
        view=render("\n".join(CAUTIONS*25))
        for s in CAUTIONS:self.assertEqual(view.splitlines().count(s),25)
    def test_near(self):
        log="thickness limit 7.0 mm\n"+"\n".join(f"part {i} thickness={x} mm" for i,x in enumerate(["2.0"]*75+["6.9","7.0","7.3"]+["4.0"]*80))
        for v in ("6.9","7.0","7.3"):self.assertIn("thickness="+v,render(log))
    def test_bare(self):
        self.assertIn("\n99\n",render("limit 10\n"+"3\n"*100+"99\n"+"3\n"*100))
    def test_older_subject(self):
        t="$ start\nK8 weight=14\n$ read\n"+"item 10 weight=10\n"*150+"K8 weight=11\n"+"item 10 weight=10\n"*200
        self.assertIn("K8 weight=11",render(t))
    def test_counterexample(self):
        # A named range still cannot identify the row with the median.
        data=[f"probe {n}: {3+n%4}" for n in range(400)]
        self.assertEqual(render("\n".join(data)),render("\n".join(data).replace("probe 50: 5","probe 50: 4")))
