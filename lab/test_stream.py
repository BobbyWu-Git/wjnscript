from test_packed import w,json,unittest,Path,itertools
import subprocess,sys
class Stream(unittest.TestCase):
    def test_pair(self):
        for k in ('composition','challenge'):
            raw=json.loads(Path(f'round11/r26/{k}/archive.json').read_bytes())['records']
            src='\n'.join(v['source'] for v in raw)
            packet=w.encode(src,stream=True)
            self.assertEqual(src,w.decode(packet))
            self.assertEqual(packet.partition('\n')[2],w.join_stream([v['wire'] for v in raw]))
            self.assertTrue(packet.startswith("P2."))
            self.assertTrue(w.check(packet,src))
            self.assertRaises(ValueError,w.decode,packet.replace("P2.","P1.",1))
    def test_long(self):
        src='\n'.join(['The login bug is fixed. All 3 tests passed. I need your review before I proceed.']*81)
        wire=w.encode(src,stream=True)
        self.assertEqual([len(x) for x in wire.split('\n')[1:]],[200,200,5])
        self.assertEqual(w.decode(wire),src)
        for s in ['aa3a','aa3aa~stuff','aa3aaaa4aa Do not proceed','00aa3', 'aa3aa'*41]:
            self.assertRaises(ValueError,w.split_stream,s)
    def test_general(self):
        for s in ['','','\r\n','🔥\n路径','~ok','X \n~yes','  ','P2.001','a\nb\n\n','\u200eOK']:
            self.assertEqual(s,w.decode(w.encode(s,stream=True)))
    def test_names(self):
        src='\n'.join(['The workshop_2026/paper-blueprint-A.svg is fixed. All 3 tests passed. I need your review before I proceed. Do not proceed.']*6)
        wire=w.encode(src,stream=True)
        self.assertEqual(wire.count('workshop_2026'),1)
        self.assertEqual(wire.count('Do not proceed.'),6)
        self.assertEqual(w.decode(wire),src)
    def test_alphabet(self):
        for seq in itertools.product(*[list(w.abc[k]) for k in 'ATFS']):
            source=w.read_line(seq[0]+seq[1]+'99'+seq[2]+seq[3],{})
            x=w.stream_signal(w.send_line(source,{}))
            self.assertEqual(w.read_line(w.restore_signal(x),{}),source)
if __name__=='__main__':unittest.main()
