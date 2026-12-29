"""D1-D5. Run from a trusted copy with /usr/bin/python3 -I -B."""
import sys,time,unittest,json
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-722'
sys.path.insert(0,str(base/'bin'))
import broker as b,permit,flow
g=b.g
class Boundary(unittest.TestCase):
    def setUp(self):
        self.body={'messages':[{},{}]}
        self.v=dict(role='Compass',stage='plan',tools=[],bodyHash=g.sha(g.encode(self.body)))
        self.c=b.Controller(SimpleNamespace(key='a'*32),'live')
        m=patch.object(b,'available',return_value=True);self.ready=m.start();self.addCleanup(m.stop)
    def test_single_use(self):
        self.c.prepare(self.v);self.c.consume(self.body)
        with self.assertRaises(g.Stop):self.c.consume(self.body)
    def test_change(self):
        self.c.prepare(self.v)
        with self.assertRaises(g.Stop):self.c.consume({'different':True})
        with self.assertRaises(g.Stop):self.c.prepare(self.v)
    def test_revoked_between_checks(self):
        self.c.prepare(self.v);self.ready.return_value=False
        with self.assertRaises(g.Stop):self.c.consume(self.body)
    def test_replay(self):
        self.c.prepare(self.v);x=self.v['authorization']
        for k,v in [('role','Forge'),('task','M0-01'),('run','b'*32),('ordinal',1),('input','0'*64),('nonce','a'*64),('stage','work'),('build','9'*64)]:
            with self.assertRaises(g.Stop):b.accept(x,dict(permissionDecision='allow',grant={**x,k:v}))
    def test_stale(self):
        self.c.prepare(self.v);self.c.deadline=0
        with self.assertRaises(g.Stop):self.c.consume(self.body)
    def test_missing_or_denied(self):
        for ans in [None,{},dict(permissionDecision='deny'),{'permissionDecision':'allow'}]:
            c=b.Controller(self.c.job,'live')
            with patch.object(b,'invoke',return_value=ans),self.assertRaises(g.Stop):c.prepare(self.v)
            with self.assertRaises(g.Stop):c.prepare(self.v)
    def test_disabled(self):
        self.ready.return_value=False
        with patch.object(b,'invoke') as hook,self.assertRaises(g.Stop):self.c.prepare(self.v)
        hook.assert_not_called()
    def test_timeout(self):
        self.c.mode='timeout'
        with self.assertRaisesRegex(g.Stop,'timed out'):self.c.prepare(self.v)
        with self.assertRaises(g.Stop):self.c.prepare(self.v)
    def test_no_sender(self):
        with patch.object(g.http.client.HTTPConnection,'request') as send,self.assertRaises(g.Stop):g.exchange(self.body)
        send.assert_not_called()
    def test_no_worker_on_timeout(self):
        self.c.prepare(self.v);self.c.consume(self.body);self.c.sent();self.c.plan(['Probe','Atlas'])
        self.c.mode='timeout'
        with self.assertRaisesRegex(g.Stop,'timed out'):self.c.prepare(dict(self.v,role='Probe',stage='work'))
        self.assertEqual(self.c.seq,1)
    def test_invalid_plan(self):
        self.c.prepare(self.v);x=self.v['authorization']
        for t in [['Probe','Probe'],['Probe','Compass'],['Atlas','Probe'],['Probe','Dispatch']]:
            self.assertFalse(permit.valid(dict(x,ordinal=1,team=t,stage='work',role=t[0])))
    def test_live_fault_journals(self):
        rows=[list(map(g.decode,f.read_bytes().splitlines())) for f in (base/'records').glob('*.jsonl')]
        for mode in ('disabled','timeout','lost'):
            trial=next(x for x in rows if x[0]['mode']==mode)
            self.assertEqual(trial[-1]['event'],'stopped')
            self.assertEqual(trial[-1]['reason'],'authorization hook timed out' if mode=='timeout' else 'hooks disabled or unavailable')
            self.assertEqual(sum(x['event']=='planned' for x in trial),int(mode=='lost'))
            self.assertEqual([x['role'] for x in trial if x['event']=='generation'],['Compass'] if mode=='lost' else [])
            self.assertFalse((base/'packages'/trial[0]['key']).exists())
if __name__=='__main__':unittest.main()
