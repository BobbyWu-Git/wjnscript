"""Offline tests. No client process starts. Keep fixtures outside the measured data."""
import json,subprocess,unittest,sys
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4
import r32b_client as c
from r32_trial import D32,get,writer,sha
import client11
def stream(*events):return b'\n'.join(json.dumps(e).encode() for e in events)
def item(kind,text='unused'):return dict(type='item.completed',item=dict(type=kind,text=text))
OK=[dict(type='thread.started',thread_id='test'),item('reasoning'),item('agent_message','ok'),dict(type='turn.completed',usage=dict(input_tokens=9,output_tokens=2))]
class Check(unittest.TestCase):
    def test_exact_transport(self):
        q=writer('mix',get(D32/'inputs.json'))
        self.assertEqual(sha(q),get(D32/'freeze.json')['prompt']['mix'])
        stub=subprocess.CompletedProcess([],0,stream(*OK),b'')
        with patch('subprocess.run',return_value=stub) as mock:
            client11.call(q,'.')
            prev=mock.call_args
            mock.reset_mock()
            self.exercise(mock, q)
            self.assertEqual(prev,mock.call_args)
    def exercise(self,runner,text='input'):
        out=Path('scratch/diagnostic32b')/(uuid4().hex+'.json')
        d=c.request(text,'.',out,lambda:None,runner)
        self.assertEqual(json.loads(out.read_bytes()),d)
        with self.assertRaises(FileExistsError):c.request(text,'.',out,lambda:None,runner)
        runner.assert_called_once()
        return d
    def test_persist(self):
        for status,payload in [
            ('provider_refusal',stream(dict(type='turn.failed',error=dict(message='Request blocked.')))),
            ('non_text_event',stream(item('tool_call'))),
            ('own_fault',b'broken'),('timeout',subprocess.TimeoutExpired('fixture',1)),('own_fault',OSError())]:
            with self.subTest(status=status),patch('subprocess.run') as mock:
                if isinstance(payload,bytes):mock.return_value=subprocess.CompletedProcess([],1,payload,b'')
                else:mock.side_effect=payload
                self.assertEqual(self.exercise(mock)['error'],status)
    def test_refusal_first(self):
        msg='Your request was flagged. '+'sample '*60
        d=c.classify(stream(item('tool_call','private'),dict(type='turn.failed',error=dict(message=msg))),1)
        self.assertEqual(d['words'],[msg]);self.assertNotIn('private',str(d))
        self.assertEqual(c.classify(stream(item('agent_message','I cannot comply with this request.')),0)['error'],'provider_refusal')
        self.assertEqual(c.classify(stream(dict(type='error',message='Usage policy violation')),1)['error'],'provider_refusal')
        self.assertEqual(c.classify(stream(item('refusal','No.')),0)['words'],['No.'])
    def test_admission(self):
        out=Path('scratch/diagnostic32b')/(uuid4().hex+'.json')
        with patch('subprocess.run') as mock:
            with self.assertRaises(RuntimeError):c.request('test','.',out,lambda:sys_guard())
            mock.assert_not_called()
            self.assertFalse(out.with_suffix('.started').exists())
    def test_services(self):
        self.assertEqual(c.classify(stream(dict(type='turn.failed',error=dict(message='temporarily unavailable'))),1)['error'],'service_error')
        self.assertEqual(c.classify(stream(*OK),0)['answer'],['ok'])
def sys_guard():raise RuntimeError('meter 71')
if __name__=='__main__':unittest.main(verbosity=2)
