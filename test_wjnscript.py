import json
import random
import subprocess
import sys
import unittest
from pathlib import Path

import wjnscript as q

ROOT = Path(__file__).parent
NOTE = "pack mugs Rome40 box8 paused24 log lids recount"
GEN = "@ Bay boats crew dock move tide\nG b e=a\nF b d=3\nL b d<=6\nQ b f!=0\nA c e=b"


def random_rows(seed=8731):
    rng = random.Random(seed)
    for _ in range(2500):
        n = rng.randrange(1, 100000)
        yield f"label coins Riga{n} box{rng.randrange(1,99)} active{rng.randrange(n+1)} tag glue check"
        obj = {role:[] for role in q.ROLES}
        names = ["spring","Dock","moons","net_4","n-3","moss","X","stage"]
        for role in obj:
            for _ in range(rng.randint(int(role in ("goal","request")),5)):
                v = rng.choice(names+[rng.randrange(10**9)])
                op = rng.choice(["=","!="] if isinstance(v,str) else ["=","!=","<=",">="])
                obj[role].append([rng.choice(names),rng.choice(names),op,v])
        yield q.encode(obj)


class Tests(unittest.TestCase):
    def test_vectors(self):
        self.assertEqual(q.decode(NOTE)["limits"],[["mugs","box","<=",8]])
        self.assertEqual(q.decode(GEN)["goal"],[["boats","move","=","Bay"]])
        for x in (NOTE,GEN):
            self.assertEqual(q.encode(q.decode(x)),x)
        obj = q.decode(GEN)
        obj["facts"] *= 2
        self.assertEqual(q.encode(obj),GEN)
        obj["facts"].append(["crew","dock","=",0])
        ref = q.encode(obj)
        obj["facts"].reverse()
        self.assertEqual(q.encode(obj),ref)

    def test_reject(self):
        for bad in [NOTE+" ", NOTE+"\n", NOTE.replace("40","040"),NOTE.replace("24","41"),
                    NOTE.replace("box8","box0"), NOTE.replace("Rome","Rôme"),"",
                    GEN.replace("dock","boats"),GEN.replace("=3","=03"),
                    GEN.replace("b d=3","b d=3 b d=3"),GEN.replace("b d=3","b z=3"),
                    GEN.replace("<=6","<=b"),GEN.replace("Bay","zed"),
                    GEN.replace("\nQ", "\r\nQ"), GEN+"\nF b d=5",GEN.replace("tide","tide z")]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                q.decode(bad)
        obj = q.decode(NOTE)
        with self.assertRaises(ValueError):
            q.decode(q.general(obj))
        for val in [True,1.0,-1,10**9,{},None,""]:
            obj["facts"][0][-1] = val
            with self.assertRaises(ValueError):
                q.encode(obj)
        with self.assertRaises(ValueError):
            q.encode({})
        with self.assertRaises(ValueError):
            q.encode(dict(obj,other=[]))

    def test_all_measured_rows(self):
        from lab.bench import cases
        for _,text,_,x in cases():
            item = x["item"]
            obj = {role:[[item,p,op,value]] for role,p,op,value in [
                ("goal",x["goal"],"=",x["site"]),("facts","target","=",x["target"]),
                ("limits",x["per"],"<=",x["max"]),("state","state","=",x["state"]),
                ("results","done","=",x["done"]),("evidence","source","=",x["evidence"]),
                ("questions","open","=",x["unknown"]),("request","action","=",x["request"])]}
            self.assertEqual(q.encode(obj),text)
            self.assertEqual(q.decode(text),obj)

    def test_boundaries(self):
        obj = q.decode(GEN)
        obj["facts"] = [["crew","dock",">=",999999999],["crew","dock","!=",0]]
        self.assertEqual(q.encode(q.decode(q.encode(obj))),q.encode(obj))
        obj["facts"] = [["crew","dock","=","v"+str(i)] for i in range(27)]
        with self.assertRaises(ValueError):
            q.encode(obj)
        obj["facts"] = []
        obj["goal"] = []
        with self.assertRaises(ValueError):
            q.encode(obj)

    def test_roundtrip(self):
        for text in random_rows():
            self.assertEqual(q.encode(q.decode(text)).encode(),text.encode())

    def test_cli(self):
        def run(command, payload):
            return subprocess.run([sys.executable,str(ROOT/"wjnscript.py"),command],input=payload,capture_output=True)
        result = run("decode",GEN.encode())
        self.assertEqual(run("encode",result.stdout).stdout,GEN.encode())
        self.assertEqual(run("check",NOTE.encode()).returncode,0)
        self.assertNotEqual(run("check",NOTE.encode()+b"\n").returncode,0)
        self.assertNotEqual(run("encode",b'{"goal":[],"goal":[]}').returncode,0)

    def test_independent_reader(self):
        texts = [NOTE,GEN]+[s.split("|")[1] for s in (ROOT/"lab"/"cases.txt").read_text().splitlines()]
        texts.extend(random_rows())
        raw = subprocess.check_output(["node",str(ROOT/"lab"/"reader.mjs")],input=json.dumps(texts).encode())
        self.assertEqual(json.loads(raw),[q.decode(t) for t in texts])


if __name__=="__main__":
    unittest.main()
