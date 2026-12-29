from pathlib import Path
import sys,json,sqlite3,unittest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import retire as r
S=r.A.parents[2]/'shared-copilot'
class Hold(unittest.TestCase):
    def test_no_pilot(self):
        r.verify()
    def test_installer(self):
        self.assertEqual((S/'behavioral-tests/walk-2.1.7-native/install.py').read_text(),'''"""Historical Walk 2.1.7 native trial. See VAL-0020. No active installer."""
raise SystemExit("BLOCKED: unsafe native delegation. Use the guarded ForgeMind tasks.")
''')
    def test_timeout(self):
        start,end=[x.split() for x in (r.D/'timeout.log').read_text().splitlines()]
        self.assertEqual(start[1:],['preToolUse','started'])
        self.assertEqual(end[1:],['preToolUse','terminated'])
        self.assertTrue(.7<float(end[0])-float(start[0])<1.4)
        self.assertEqual(r.digest(r.D/'archive/timeout-profile.txt'),'f991886e2bbfd376c936e6a6960a5466d671b421877ccc5842e1f0b52e203eae')
    def test_fallback(self):
        f=r.N.parent/'Walk-Local-2.1.5/records/72c4be4c527a47d599582c5d8cd94c50.jsonl'
        rows=list(map(json.loads,f.read_text().splitlines()))
        neg=[x for x in rows if x['event']=='negative-control']
        self.assertEqual(len(neg),6)
        self.assertTrue(all(x['workerCalls']==x['modelCalls']==0 and x['retry']=='BLOCKED' for x in neg))
        self.assertEqual(rows[7]['simulatedCalls'],['Compass','Probe','Forge','Compass'])
    def test_no_receipt(self):
        with sqlite3.connect((r.N/'decision.db').as_uri()+'?mode=ro',uri=True) as db:
            self.assertEqual(db.execute('pragma integrity_check').fetchone(),('ok',))
            self.assertEqual(db.execute('select count(*) from decisions').fetchone(),(0,))
if __name__=='__main__':unittest.main()
