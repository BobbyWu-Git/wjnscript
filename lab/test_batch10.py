import copy,unittest
from wjngroup import receive,batches
from r10_run import *

def example(i):
    j=job("new",i)
    rr=D/"new/runs"/f"{i:02}-wide"
    return (dict(events=j["events"],codes=[get(p)["answer"][-1] for p in sorted(rr.glob("review*.json"))]),
        [dict(pairs=e["pairs"],bins=[list(p) for p in r["mapping"]]) for e,r in zip(j["events"],j["records"])])
class Batch(unittest.TestCase):
    def test_actual(self):
        for i in range(1,21):
            if job("new",i)["has_map"]:
                doc,maps=example(i)
                v=receive(doc,maps);r=get(D/"new/runs"/f"{i:02}-wide"/"record.json")
                self.assertEqual(v["filing"],"".join(r["filing"]))
                self.assertEqual(v["log"]["alerts"],[x["notice"] for x in r["notices"]])
    def test_missing(self):
        doc,maps=example(10);doc["codes"]=[]
        self.assertIsNone(receive(doc,maps)["filing"])
        for invalid in ["AAAAAAA1","AB C","AA","HOLD",1]:
            with self.assertRaises(ValueError):receive(dict(doc,codes=[invalid]),maps)
    def test_map(self):
        doc,maps=example(10)
        for bad in [maps[::-1],maps[:-1],[],None]:
            with self.assertRaises(ValueError):receive(doc,bad)
    def test_gaps(self):
        doc,maps=example(9)
        doc["events"][1]["at"]=10**10
        self.assertEqual([t for t,g,h in batches(doc["events"])],[5,10**10])
    def test_urgent(self):
        doc,maps=example(10)
        doc["events"][2]["notices"]=[dict(kind="warning",sentence="The new sheet conflicts.")]
        a=list(batches(doc["events"]))
        self.assertTrue(a[0][2]);self.assertEqual(a[0][0],a[1][0])
        self.assertEqual(sum(len(v[1]) for v in a),7)
