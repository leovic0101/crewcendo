import sys,sqlite3,http.client,threading,tempfile,unittest,json
from pathlib import Path
from urllib.parse import urlencode
from contextlib import closing
sys.path.insert(0,str(Path(__file__).resolve().parent))
import flow as f
g,c,a=f.g,f.c,f.a
class Checks(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name).resolve()/'fake.db'
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("""CREATE TABLE decisions(release TEXT PRIMARY KEY, evidence TEXT NOT NULL, run TEXT NOT NULL, choice TEXT NOT NULL CHECK(choice IN ('ACCEPT','DECLINE')), utc TEXT NOT NULL, owner INTEGER NOT NULL, digest TEXT NOT NULL)""")
        self.path.chmod(0o600)
        self.m=dict(key='c'*32,last={'key':'c'*32},eligible=True,release='a'*64,evidence='b'*64,receipt=None,items=[],state='Ready for review',info={})
    def receipt(self):
        with closing(c.connect(self.path)) as db:return c.decision(db,self.m['release'])
    def send(self,s,choice='ACCEPT',**change):
        s.submit(dict(choice=[choice],pin=[s.pin],token=[s.token]),lambda:dict(self.m,**change),lambda m,x:c.record(self.path,m,x))
    def test_work_identity(self):
        self.send(c.Session(self.m))
        self.assertEqual(self.receipt()[3],'ACCEPT')
        with self.assertRaises(g.Stop):self.send(c.Session(self.m))
        self.m.update(release='z'*64,last={'key':'d'*32})
        self.send(c.Session(self.m),'DECLINE')
        self.assertEqual(self.receipt()[3],'DECLINE')
    def test_stale_or_blocked(self):
        for x in [dict(eligible=False),dict(evidence='changed')]:
            with self.assertRaises(g.Stop):self.send(c.Session(self.m),**x)
        s=c.Session(self.m);s.limit=0
        with self.assertRaises(g.Stop):self.send(s)
        self.assertIsNone(self.receipt())
    def test_defer(self):
        s=c.Session(self.m)
        self.send(s,'DEFER')
        with self.assertRaises(g.Stop):self.send(s)
        self.assertIsNone(self.receipt())
    def test_scope(self):
        for bad in ['M0-03 and M0-02','M0-03 deploy changes','M0-05','M0-03 retry']:
            with self.assertRaises(g.Stop):g.goal_id(bad)
    def test_trace(self):
        p=g.read_policy()
        result=g.Session(g.test_host(p)).run(g.EXAMPLE)
        original=a.package(g.EXAMPLE,result,p,'a'*32)['tasks.md']
        tests=f.controls('M0-03',original)
        self.assertEqual(set(tests),{'VER-01','VER-02','AT-29'})
        with self.assertRaises(g.Stop):a.evaluate('M0-03',original,original+'extra')
    def test_tamper(self):
        key='a'*32
        root=self.path.parent
        path=root/'packages'/key
        path.mkdir(parents=True,mode=0o700)
        (path/'tasks.md').write_text('changed')
        with self.assertRaises(g.Stop):c.package(root,key,dict(files={'tasks.md':g.sha(b'original')}))
    def test_hold(self):
        r=dict(status='UNCONFIRMED',alerts=[],findings=[])
        v=dict(status='TRACE_MATCH',responses=dict(Sentinel=dict(result='MATCH',omissionTest='Remove a single test from the set',coverageRisk='Do not count the partial test as complete',independentReplay='Check each result against the required IDs')))
        self.assertFalse(f.reasons(r,v,None))
        for change in [dict(status='OPEN'),dict(alerts=['risk']),dict(findings=[dict(kind='GAP')])]:
            self.assertTrue(f.reasons(dict(r,**change),v,None))
        self.assertTrue(f.reasons(r,v,dict(hold=True)))
        self.assertTrue(f.reasons(r,dict(v,status='HOLD'),None))
    def test_wrong_condition(self):
        def check(text):return f.scope_issue('M0-03',dict(sources=[dict(contribution=text)]))
        self.assertTrue(check('VER-01 missing proposal key'))
        self.assertTrue(check('VER-01 VER-02 AT-29 are present'))
        self.assertFalse(check('VER-01 absent while VER-02 and AT-29 remain partial'))
    def test_schema(self):
        p=g.read_policy()
        body=g.body_for(p,'Probe','work',dict(task='M0-03',goal=g.EXAMPLE))
        self.assertEqual(body['format']['properties']['action']['minLength'],20)
        self.assertNotIn('prior',body['messages'][1]['content'])
        self.assertNotIn('tools',body)
    def test_conflicting_label(self):
        p=g.read_policy()
        result=g.Session(g.test_host(p)).run(g.EXAMPLE)
        final=result['final']
        final['assessments']['Probe']['relation']='DISAGREES'
        r=g.assess(final,['Probe','Forge'],'M0-03',g.scope(p,'M0-03'),[],result['completed'],result['review']['declared'])
        self.assertEqual(r['status'],'OPEN')
        self.assertTrue(any(x['kind']=='UNCERTAIN' for x in r['findings']))
    def test_http(self):
        m=self.m
        s=c.Session(m)
        def commit(data):
            s.submit(data,lambda:m,lambda view,choice:c.record(self.path,view,choice))
            return dict(m,state='Accepted',eligible=False,receipt=self.receipt())
        with c.HTTPServer(('127.0.0.1',0),c.handler(s,m,commit)) as server:
            thread=threading.Thread(target=server.serve_forever,args=(0.02,),daemon=True)
            thread.start()
            try:
                def post(origin):
                    with closing(http.client.HTTPConnection(*server.server_address,timeout=3)) as client:
                        client.request('POST',s.path,urlencode(dict(token=s.token,pin=s.pin,choice='ACCEPT')),{'Origin':origin,'Content-Type':'application/x-www-form-urlencoded'})
                        resp=client.getresponse()
                        return resp.status,resp.read()
                self.assertEqual(post('https://example.invalid')[0],403)
                self.assertIsNone(self.receipt())
                url='http://127.0.0.1:'+str(server.server_port)
                self.assertIn(b'Accepted',post(url)[1])
                self.assertEqual(post(url)[0],403)
            finally:server.shutdown();thread.join()
        self.assertEqual(self.receipt()[3],'ACCEPT')
if __name__=='__main__':unittest.main()
