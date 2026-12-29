from pathlib import Path
import sys,unittest,io,json,tempfile,sqlite3,http.client,threading,contextlib
from unittest.mock import patch
from urllib.parse import urlencode
R=Path.home()/'Documents/Codex/Walk-Native-2.1.7'
sys.path.insert(0,str(R))
import decision as d,gate as g
c=d.c
class Test(unittest.TestCase):
    def setUp(self):
        td=tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup)
        self.root=Path(td.name).resolve()
        self.db=self.root/'temp.db'
        with sqlite3.connect(self.db) as db:db.execute(Path(__file__).with_name('schema.sql').read_text())
        p=patch.object(c,'DB',self.db);p.start();self.addCleanup(p.stop)
    def test_denial_latches(self):
        with patch.object(g,'R',self.root),patch.object(g,'verify',return_value=None),contextlib.redirect_stdout(io.StringIO()):
            for role in ['forge','probe']:
                raw=json.dumps(dict(sessionId='s',toolCallId='1',toolName='task',toolArgs=dict(agent_type='fm217-'+role,prompt='FM217 independently assess the supplied packet'))).encode()
                with patch.object(sys,'stdin',io.TextIOWrapper(io.BytesIO(raw))),patch.object(sys,'argv',['gate','compass','pre']),self.assertRaises(SystemExit):g.main()
            self.assertEqual([json.loads(x)['ok'] for x in (self.root/'events').read_text().splitlines()],[False,False])
    def test_route(self):
        a={'agent_type':'fm217-probe','prompt':'FM217 independently assess the supplied packet'}
        self.assertTrue(g.check('task',a,0))
        for x in [dict(mode='background'),dict(model='other'),dict(agent_type='fm217-compass'),dict(prompt='FM217 coached'),dict(name='bad/name')]:
            self.assertFalse(g.check('task',{**a,**x},0))
        for tool in ['bash','edit','read','runSubagent','approve']:self.assertFalse(g.check(tool,a,0))
        self.assertFalse(g.check('task',a,3))
    def test_stale(self):
        s=c.Session(d.model())
        with self.assertRaises(ValueError):s.submit(dict(pin=[s.pin],token=[s.token],choice=['ACCEPT']),lambda:dict(d.model(),evidence='changed'),lambda *_:self.fail())
    def test_approval(self):
        m=d.model();s=c.Session(m)
        def commit(data):
            s.submit(data,d.model,lambda view,choice:c.record(self.db,view,choice))
            return d.model()
        with c.HTTPServer(('127.0.0.1',0),c.handler(s,m,commit)) as server:
            t=threading.Thread(target=server.serve_forever,args=(.02,),daemon=True);t.start()
            def call(op):
                with contextlib.closing(http.client.HTTPConnection(*server.server_address,timeout=4)) as cl:
                    cl.request(op,s.path,urlencode(dict(pin=s.pin,token=s.token,choice='ACCEPT')) if op=='POST' else None,{'Origin':'http://127.0.0.1:'+str(server.server_port),'Content-Type':'application/x-www-form-urlencoded'})
                    r=cl.getresponse();return r.status,r.read()
            try:
                status,page=call('GET');self.assertEqual(status,200);self.assertIn(m['evidence'].encode(),page);self.assertNotIn(b' checked',page)
                self.assertEqual(call('POST')[0],200);self.assertEqual(call('POST')[0],403)
                self.assertEqual(d.model()['state'],'ACCEPT')
                with self.assertRaises(ValueError):c.record(self.db,m,'DECLINE')
            finally:server.shutdown();t.join()
    def test_tamper(self):
        p=self.root/'fake';p.write_bytes(b'x')
        with self.assertRaises(ValueError):d.pinned(p,d.sha(b'y'))
if __name__=='__main__':unittest.main()
