import json,unittest,itertools,subprocess,sys
from pathlib import Path
import wjnpacket as w
class Packed(unittest.TestCase):
    def test_winner(self):
        data=json.loads(Path('round11/r20/2/archive.json').read_bytes())['records']
        src='\n'.join(v['source'] for v in data)
        pack=w.encode(src)
        self.assertEqual(w.decode(pack),src)
        self.assertEqual(pack.split('\n')[1:],[z['wire'] for z in data])
        self.assertTrue(w.check(pack,src))
        self.assertFalse(w.check(pack,src.replace("3 tests","4 tests")))
        self.assertRaises(ValueError,w.decode,pack.replace('3+s','4+s'))
        self.assertRaises(ValueError,w.decode,pack.replace('before','after'))
        self.assertRaises(ValueError,w.decode,pack.replace('ود','دو',1))
    def test_empty_and_escapes(self):
        for s in ['','\n','~','X','  ','#003','ود3+s','هل هذه النسخة جاهزة؟','待つ。','中文\nไทย','a\r\nb\n\n','123\n\u2028','\ufefftest','text\x00']:
            packet=w.encode(s)
            self.assertEqual(w.decode(packet),s)
        self.assertRaises(ValueError,w.decode,'')
        self.assertRaises(ValueError,w.decode,'xx\n~abc')
    def test_all_roles(self):
        self.assertEqual(len(w.abc),4)
        cnt=0
        for values in itertools.product(*[list(w.abc[k]) for k in 'ATFS']):
            a,t,f,s=values;packet=a+t+"000"+f+s
            meaning=w.read_line(packet,{})
            self.assertEqual(w.send_line(meaning,{}),packet)
            cnt+=1
        self.assertEqual(cnt,80000)
    def test_long_name(self):
        line="The workshop_2026/paper-blueprint-A.svg is fixed. All 3 tests passed. I need your review before I proceed."
        src='\n'.join([line+' Do not release.']*4)
        x=w.encode(src)
        self.assertEqual(w.decode(x),src)
        self.assertEqual(x.count("paper-blueprint"),1)
        self.assertEqual(x.count("Do not release."),4)
        self.assertRaises(ValueError,w.read_line,"ود3+A",{})
        self.assertRaises(ValueError,w.read_line,"ود3+A A=not allowed",{})
    def test_safety(self):
        m="The login bug is fixed. All 3 tests passed. I need your review before I proceed."
        for tail in [' Do not ship.',' 带上原件。',' Do not trim. \\n',' Approval might be withdrawn.','  End.','\tNO','\r','\u200b']:
            self.assertEqual(w.decode(w.encode(m+tail)),m+tail)
        for prefix in ['Risk unknown. ','Forbidden. ','The owner may change this. ']:
            self.assertIn('~'+prefix,w.encode(prefix+m))
    def test_wrong_reference(self):
        self.assertRaises(ValueError,w.decode,'P034\nA=abc\nA=def')
        self.assertRaises(ValueError,w.read_line,'あ!!',{})
if __name__=="__main__":unittest.main()
