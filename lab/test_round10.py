import unittest,copy,itertools
from r10_run import *
from r10_practice import sample,atlas
from r10_review import issues,program,lock,C
class Round10(unittest.TestCase):
    def test_arithmetic(self):
        for n in (3,5,7):
            for i in range(1,13):
                records=sample(i,n)
                src=[[p for p in r['pairs']] for r in records]
                dst=[r['mapping'] for r in records]
                letters=''.join('ABCD'[2*r['pairs'][0].index(r['key'][0])+r['pairs'][1].index(r['key'][1])] for r in records)
                index=int(''.join(str("ABCD".index(x)) for x in letters),4)
                self.assertEqual(uncode(atlas(n)[index],n,'direct'),letters)
                self.assertEqual(uncode(letters,n,'vector'),letters)
                self.assertEqual(local(letters,src,dst)[1],''.join(r['target'] for r in records))
    def test_unknown(self):
        for answer in ("","AAA ","CCC.","???","AB", "HOLD"):
            with self.assertRaises(ValueError):uncode(answer,3,"vector")
        with self.assertRaises(ValueError):uncode("new concern!",5,"direct")
        with self.assertRaises(ValueError):local("B",[[["A","B"],["C","D"]]],[[["X","X"],["C","D"]]])
    def test_receipt_zero(self):
        from r10_client import validate
        for field in ("input_tokens","output_tokens"):
            u=dict(input_tokens=20,output_tokens=1,cached_input_tokens=10,cache_write_input_tokens=0)
            u[field]=0
            with self.assertRaises(RuntimeError):validate({"usage":u},None)
    def test_clocks(self):
        for i in range(1,21):
            j=job("new",i)
            es=j["events"]
            for cap in (2,3,5,7):
                plan=list(slots(es,cap))
                self.assertEqual([k for action,t,row,l in plan if action=="review" for k in row],list(range(len(es))))
                self.assertTrue(all(len(row)<=cap for _,_,row,_ in plan))
                for k,e in enumerate(es):
                    sent=next(t for action,t,row,l in plan if action=="review" and k in row)
                    self.assertLessEqual(e["at"],sent);self.assertLessEqual(sent,e["at"]+5)
                    if e['notices'] or e["stats"]["exit"]:
                        self.assertTrue(any(a=="hold" and t==e["at"] and l for a,t,r,l in plan))
                        self.assertEqual(e["at"],sent)
    def test_agreement(self):
        verify()
        self.assertEqual(get(C/"freeze.json"),lock())
        for i in range(1,11):
            j=get(C/"cases"/f"{i:02}"/"case.json")
            self.assertEqual([k for k,v in j["tests"].items() if all(v)],[j["expected"]])
            self.assertTrue(all("0" not in x for x in [j["expected"]]))
            self.assertEqual(program(i,(0,0)),(C/"cases"/f"{i:02}"/"before.py").read_text())
            self.assertFalse(all(j["tests"]["00"][:3]))
            self.assertFalse(all(j["tests"]["00"][3:]))
if __name__=="__main__":unittest.main()
