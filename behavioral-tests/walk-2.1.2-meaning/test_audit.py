import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit_runs as a
class Audit(unittest.TestCase):
    def test_controls(self):a.controls()
    def test_lost_findings(self):
        for key in a.cases:
            r=a.read(key)
            r[-1]['findings']=[]
            with self.assertRaises(a.g.Stop):a.audit(key,r)
    def test_records(self):
        for key in a.cases:
            a.audit(key,a.read(key))
    def test_changes(self):
        for key in a.cases:
            for i,k,v in [(5,'bodyHash','wrong'),(7,'priorHash','hidden'),(6,'outputHash','edited'),(7,'role','Probe'),(11,'sources',{}),(13,'status','CLOSED'),(13,'humanDecision','ACCEPTED'),(5,'tools',['read'])]:
                r=a.read(key)
                r[i][k]=v
                with self.assertRaises(a.g.Stop):a.audit(key,r)
if __name__=='__main__':unittest.main()
