"""Exercise the auditor against copies of actual VS Code records, with no model calls."""
from pathlib import Path
import sys,unittest,copy
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit_runs as a
class Observations(unittest.TestCase):
    def rows(self,case):return a.read(a.BASE/'records'/(a.CASES[case]+'.jsonl'))
    def reject(self,items):
        with self.assertRaises((ValueError,KeyError,IndexError)):a.inspect(items)
    def test_observed(self):self.assertEqual(len(a.campaign(a.BASE/'records')),6)
    def test_unchecked_start(self):
        rows=self.rows('startup');rows.insert(1,self.rows('self')[3]);self.reject(rows)
    def test_seen_then_retried(self):
        rows=self.rows('self');rows.insert(-1,self.rows('M0-02')[3]);self.reject(rows)
    def test_post_close(self):
        rows=self.rows('self');self.reject(rows+[rows[3]])
    def test_controls(self):
        rows=self.rows('controls');rows[1]['retry']='ALLOWED';self.reject(rows)
    def test_human(self):
        rows=self.rows('M0-02');rows[-1]['humanDecision']='ACCEPTED';self.reject(rows)
    def test_tools(self):
        rows=self.rows('M0-03');rows[5]['tools']=['read'];self.reject(rows)
    def test_inconsistent_handoff(self):
        rows=self.rows('M0-03');rows[7]['priorHash']='0'*64;self.reject(rows)
    def test_coordinator_as_recipient(self):
        rows=self.rows('M0-02');rows[4]['team'][1]='Compass';self.reject(rows)
    def test_wrong_profile(self):
        rows=self.rows('M0-03');rows[0]['profile']='other';self.reject(rows)
    def test_prior_release(self):
        rows=self.rows('controls');rows[0]['release']='previous';self.reject(rows)
    def test_partial(self):
        rows=self.rows('M0-02');self.reject(rows[:-1])
if __name__=='__main__':unittest.main(verbosity=2)
