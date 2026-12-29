import sys,unittest,tempfile,sqlite3,json,threading,http.client
from pathlib import Path
from urllib.parse import urlencode
from contextlib import closing
sys.path.insert(0,str(Path(__file__).resolve().parent))
import center as c
class Dashboard(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.p=Path(temp.name).resolve()/'demo.db'
        with closing(sqlite3.connect(self.p)) as db:
            db.execute("""CREATE TABLE decisions(release TEXT PRIMARY KEY, evidence TEXT NOT NULL, run TEXT NOT NULL, choice TEXT NOT NULL CHECK(choice IN ('ACCEPT','DECLINE')), utc TEXT NOT NULL, owner INTEGER NOT NULL, digest TEXT NOT NULL)""")
        self.p.chmod(0o600)
        self.item=dict(key='a'*32,version='2.1.5',action='validate',stamp=c.now(),hash='c'*64,roles=['Sentinel'],status='Ready',notes={},count=19)
        self.m=c.summary([self.item],'b'*64,None)
    def stored(self):
        with closing(c.connect(self.p)) as db:return c.decision(db,self.m['release'])
    def send(self,s,choice='ACCEPT',view=None,**changes):
        data=dict(token=[s.token],pin=[s.pin],choice=[choice])
        data.update(changes)
        s.submit(data,lambda:view or self.m,lambda m,d:c.record(self.p,m,d))
    def test_replay(self):
        base=c.BASE.parent/'Walk-Local-2.1.4.12'
        def rows(k):return [json.loads(x) for x in (base/'records'/(k+'.jsonl')).read_bytes().splitlines()]
        k='bb6d58ca0e434e35a13867d0223f05f2'
        log=rows('ec9e3ce7a425403c9c8dcfed2b48a921')+rows(k)[1:]
        doc=json.loads((base/'packages'/k/'review.json').read_bytes())
        self.assertTrue(c.qualify(log,doc))
        doc['hold']=True
        self.assertFalse(c.qualify(log,doc))
        doc['checks']['independent'].pop()
        with self.assertRaises(c.g.Stop):c.qualify(log,doc)
    def test_invalid(self):
        for changed in [dict(pin=['']),dict(token=['wrong']),dict(pin=['a','b'])]:
            with self.assertRaises(c.g.Stop):self.send(c.Session(self.m),**changed)
        s=c.Session(self.m)
        s.limit=0
        with self.assertRaises(c.g.Stop):self.send(s)
        with self.assertRaises(c.g.Stop):self.send(c.Session(self.m),view=dict(self.m,evidence='changed'))
        self.assertIsNone(self.stored())
    def test_defer(self):
        s=c.Session(self.m)
        self.send(s,'DEFER')
        with self.assertRaises(c.g.Stop):self.send(s)
        self.assertIsNone(self.stored())
    def test_decline_and_corruption(self):
        self.send(c.Session(self.m),'DECLINE')
        self.assertEqual(self.stored()[3],'DECLINE')
        with self.assertRaises(c.g.Stop):self.send(c.Session(self.m))
        with closing(c.connect(self.p)) as db:db.execute("update decisions set choice='ACCEPT'")
        with self.assertRaises(c.g.Stop):self.stored()
    def test_hold(self):
        for key in ['Hold','Stopped','Draft']:
            view=c.summary([dict(self.item,action='review',status=key),self.item],self.m['release'],None)
            with self.assertRaises(c.g.Stop):c.Session(view)
        self.assertFalse(c.summary([],self.m['release'],None)['eligible'])
    def test_report(self):
        self.item['notes']={'coverage':'<script>unsafe</script>'}
        body=c.render(self.m)
        self.assertIn(b'&lt;script&gt;',body)
        for value in [b'<form',b'<script',b'@@',b'/Users/']:self.assertNotIn(value,body)
    def test_http(self):
        s=c.Session(self.m)
        def commit(data):
            s.submit(data,lambda:self.m,lambda m,d:c.record(self.p,m,d))
            return c.summary([self.item],self.m['release'],self.stored())
        with c.HTTPServer(('127.0.0.1',0),c.handler(s,self.m,commit)) as server:
            t=threading.Thread(target=server.serve_forever,args=(0.02,),daemon=True)
            t.start()
            try:
                def call(method='POST',origin=None):
                    with closing(http.client.HTTPConnection(*server.server_address,timeout=3)) as client:
                        client.request(method,s.path,urlencode(dict(token=s.token,pin=s.pin,choice='ACCEPT')),{'Origin':origin or 'http://127.0.0.1:'+str(server.server_port),'Content-Type':'application/x-www-form-urlencoded'})
                        r=client.getresponse()
                        self.assertEqual(r.getheader("Referrer-Policy"),"origin")
                        return r.status,r.read()
                self.assertIn(b'<form',call('GET')[1])
                self.assertEqual(call(origin='https://example.invalid')[0],403)
                self.assertIsNone(self.stored())
                self.assertIn(b'Accepted',call()[1])
                self.assertEqual(call()[0],403)
            finally:server.shutdown();t.join()
        self.assertEqual(self.stored()[3],'ACCEPT')
        self.assertEqual(c.summary([dict(self.item,hash='changed')],self.m['release'],self.stored())['state'],'Historical decision')
if __name__=='__main__':unittest.main()
