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

import json,random,subprocess,sys,unittest
from wjnscript import channel, logic
from wjnscript.delta import NeedSnapshot

class Protocol(unittest.TestCase):
    def test_lost_duplicate_reordered(self):
        old=[{"0":"1"},{"1":"A"}]
        new=[{"2":"2"},{"1":"A","2":"B"}]
        last=[{"0":"2"},{"1":"A","2":"B"}]
        frame=channel.delta(old,new)
        self.assertEqual(channel.apply(old,frame),new)
        for state in (None,new,last):
            with self.assertRaises(NeedSnapshot):channel.apply(state,frame)
        with self.assertRaises(NeedSnapshot):channel.apply(old,channel.delta(new,last))
        self.assertEqual(channel.apply(None,channel.full(last)),last)
        self.assertEqual(old,[{"0":"1"},{"1":"A"}])
    def test_changes(self):
        rng=random.Random(4076)
        state=[{},{}]
        for j in range(1000):
            nxt=[state[0].copy(),state[1].copy()]
            key=str(j%5)
            if key in nxt[0] and rng.random()<.3:
                del nxt[0][key]
            else:
                ref=str(j)
                nxt[0][key]=ref
                nxt[1][ref]="计数|=;"+str(j)
            self.assertEqual(channel.apply(state,channel.delta(state,nxt)),nxt)
            state=nxt
    def test_canonical(self):
        self.assertEqual(channel.handover(["z","a","a"]),"a\nz")
        for s in ["a\n", "z\na","a\na"," a"]:
            with self.assertRaises(ValueError):channel.claims(s)
        for s in ["=0:2\n1 X","=0:1\n1 X\n1 X","=00:1\n1 X"]:
            with self.assertRaises(NeedSnapshot):channel.apply(None,s)
    def test_logic(self):
        obj={"fact":[["ready"]],"if":[["ready","queued"],["queued","live"]],
             "negative":[["live"]],"order":[["read","review","accept"]],
             "tentative":[["hot"]],"source":[["North","level=4.8 m"]]}
        self.assertEqual(logic.derive(obj,[]),({"ready","queued","live"},{"live"}))
        self.assertTrue(logic.bound("1.20","<=","1.2"))
        wire=logic.encode(obj)
        self.assertEqual(logic.encode(logic.decode(wire)),wire)
        with self.assertRaises(ValueError):logic.encode({"if":[["a"]]})
        with self.assertRaises(ValueError):logic.encode({"fact":[["a;b"]]})
    def test_all_wire_samples(self):
        from render import allrows
        for row in allrows("slots"):
            self.assertEqual(logic.encode(logic.decode(row)),row)
        for row in allrows("final"):
            self.assertEqual(channel.handover(channel.claims(row)),row)
    def test_pipe(self):
        def call(cmd,t):
            return subprocess.run([sys.executable,"-m","wjnscript",cmd,"--form","message"],input=t,capture_output=True,cwd=ROOT)
        wire=call("encode",json.dumps(["先登记","后称重"]).encode()).stdout
        self.assertEqual(call("check",wire).returncode,0)
        self.assertEqual(json.loads(call("decode",wire).stdout),["先登记","后称重"])
