"""Destructive faults only against fresh disposable fixtures on this checkout's volume."""
import sys,os,tempfile,json,subprocess,sqlite3,unittest,shutil,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import conductor as c
import ledger as L
from unittest.mock import patch
os.umask(0o077)
def entry(n=1):return dict(version=n,choice=None,brief='1'*64,report='2'*64,file='DEC-0100_test.html')
def decide(db,letter='B'):
    L.append(db,'decision','DEC-0100',dict(entry(),choice=letter,uid=os.getuid(),utc=L.now()))
def worker(folder,mode):
    with L.transaction(folder) as db:
        decide(db,'A' if mode=='A' else 'B')
        if mode=='before':
            db.execute('PRAGMA cache_size=2')
            for i in range(250):
                db.execute("INSERT INTO messages VALUES(?,?,?)",(str(i),'x'*4000,'QUEUED'))
            print('READY',flush=True);time.sleep(40)
    if mode=='after':print('READY',flush=True);time.sleep(40)
class Drill(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory(prefix='.walk-drill-',dir=str(c.ROOT))
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.state=self.root/'state'
        with L.transaction(self.state,True) as db:
            L.append(db,'decision','DEC-0100',entry())
            self.initial=L.snapshot(db)
    def snap(self):
        with L.transaction(self.state) as db:return L.snapshot(db)
    def child(self,mode):
        p=subprocess.Popen([sys.executable,'-I','-B',__file__,str(self.state),mode],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        def cleanup():
            if p.poll() is None:p.kill()
            p.communicate()
        self.addCleanup(cleanup);return p
    def crash(self,mode):
        import select
        p=self.child(mode)
        self.assertTrue(select.select([p.stdout],[],[],15)[0])
        self.assertEqual(p.stdout.readline().strip(),'READY')
        if mode=='before':self.assertGreater((self.state/(L.DB+'-journal')).stat().st_size,512)
        p.kill();self.assertEqual(p.wait(10),-9)
    def test_01_crash_uncommitted(self):
        self.crash('before');self.assertEqual(self.snap(),self.initial)
    def test_02_crash_committed(self):
        self.crash('after')
        with L.transaction(self.state) as db:
            self.assertEqual(L.snapshot(db)['events'],2)
            self.assertEqual(L.verify(db)[0]['DEC-0100',1]['choice'],'B')
    def test_03_competing_processes(self):
        with L.transaction(self.state) as db:
            children=[self.child(k) for k in 'AB']
            time.sleep(.35)
            self.assertTrue(all(p.poll() is None for p in children))
        results=[(p.communicate(timeout=15),p.returncode) for p in children]
        self.assertEqual(sorted(r for _,r in results),[0,1])
        self.assertIn('workflow check failed',next(out[1] for out,r in results if r))
        self.assertEqual(self.snap()['events'],2)
    def test_04_backup_restore(self):
        p,m=L.backup(self.state)
        self.assertEqual(L.restore(p,self.root/'recovered'),self.initial)
        with self.assertRaises(ValueError):L.restore(p,self.state)
    def test_05_bad_backup(self):
        p,m=L.backup(self.state);p.write_bytes(p.read_bytes()[:512])
        with self.assertRaises(ValueError):L.restore(p,self.root/'bad')
    def test_06_modified_projection(self):
        with L.connect(self.state/L.DB) as db:db.execute("UPDATE decisions SET phase='DECIDED'")
        with self.assertRaises(ValueError):self.snap()
    def test_07_damaged_database_recovery(self):
        p,m=L.backup(self.state)
        (self.state/L.DB).write_bytes(b'corrupt'*100)
        with self.assertRaises(sqlite3.DatabaseError):self.snap()
        self.assertEqual(L.restore(p,self.root/'restored'),self.initial)
    def test_08_modified_history(self):
        with L.connect(self.state/L.DB) as db:db.execute("UPDATE events SET body='{}'")
        with self.assertRaises(ValueError):self.snap()
    def test_09_missing_database(self):
        (self.state/L.DB).rename(self.root/'moved')
        with self.assertRaises(sqlite3.Error):
            with L.transaction(self.state,True):pass
    def test_10_routes(self):
        with patch.object(c,'STATE',self.state):
            self.assertEqual(len(L.ROUTES),41)
            for a,b in L.ROUTES:
                key=c.operate(['offer',a,b,'finding','RISK-0100'])['id']
                self.assertEqual(c.operate(['inbox',b])[0]['id'],key)
                with self.assertRaises(ValueError):c.operate(['ack',key,a])
                c.operate(['ack',key,b])
                with self.assertRaises(ValueError):c.operate(['ack',key,b])
    def test_11_denied(self):
        with patch.object(c,'STATE',self.state):
            for row in [('Forge','Forge','finding','REQ-0001'),('Compass','Atlas','approve','REQ-0001'),('Compass','Atlas','proposal','../key')]:
                with self.assertRaises(ValueError):c.operate(['offer',*row])
            key=c.operate(['offer','Compass','Atlas','proposal','TASK-0001'])['id']
            c.operate(['cancel',key,'Compass'])
            self.assertFalse(c.operate(['inbox','Atlas']))
    def test_12_rollback_on_error(self):
        with self.assertRaises(RuntimeError):
            with L.transaction(self.state) as db:
                decide(db);raise RuntimeError()
        self.assertEqual(self.snap(),self.initial)
if __name__=='__main__':
    if len(sys.argv)==3:
        folder=Path(sys.argv[1]).resolve()
        L.require(folder.parent.parent==c.ROOT and folder.parent.name.startswith('.walk-drill-') and folder.name=='state' and sys.argv[2] in ('before','after','A','B'))
        worker(folder,sys.argv[2])
    else:
        print('Volume',c.ROOT,'device',c.ROOT.stat().st_dev,'SQLite',sqlite3.sqlite_version,flush=True)
        unittest.main(verbosity=2)
