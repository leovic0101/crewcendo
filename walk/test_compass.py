import sys,unittest,tempfile,shutil,sqlite3,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import compass as c

class Pilot(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.r=Path(tmp.name).resolve()
        for name in json.loads((c.HERE/'pilot.json').read_text())|{'walk/pilot.json':''}:
            p=self.r/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(c.ROOT/name,p)
        self.f=self.r/'specs'/c.FEATURE
    def mutate(self,file,old,new):
        p=self.f/file;s=p.read_text();self.assertIn(old,s);p.write_text(s.replace(old,new,1))
        with self.assertRaises(ValueError):c.analyze(self.r)
    def test_cycle(self):self.mutate('tasks.md','Scout | -','Scout | T004')
    def test_owner(self):self.mutate('tasks.md','Sentinel','Forge')
    def test_gate(self):self.mutate('tasks.md','T001,T002,T003','T001,T003')
    def test_unknown(self):self.mutate('tasks.md','T005 | FR-002','T099 | FR-002')
    def test_clarification(self):self.mutate('spec.md','Only local','[NEEDS CLARIFICATION] Only local')
    def test_coverage(self):self.mutate('checklists/requirements.md','[x]','[ ]')
    def test_missing(self):
        (self.f/'plan.md').unlink()
        with self.assertRaises(ValueError):c.analyze(self.r)
    def test_altered(self):
        c.execute(self.r,'step')
        (self.f/'plan.md').write_text((self.f/'plan.md').read_text()+'changed')
        with self.assertRaises(ValueError):c.execute(self.r,'run')
    def test_stale_during_run(self):
        def alter(root,g):
            (root/'walk/summary.py').write_text('changed')
            return 'bad'
        with self.assertRaises(ValueError):c.execute(self.r,'step',alter)
    def test_modified_evidence(self):
        c.execute(self.r,'step')
        with sqlite3.connect(str(next((self.r/'.walk/compass').glob('*.sqlite3')))) as db:
            db.execute("UPDATE evidence SET result='altered'")
        with self.assertRaises(ValueError):c.execute(self.r,'status')
    def test_gate_failure(self):
        def stop(root,g):
            if g=='tests':raise ValueError('fixture failure')
            return c.gate(root,g)
        with self.assertRaises(ValueError):c.execute(self.r,'run',stop)
        state=c.execute(self.r,'status')
        self.assertEqual(state['eligible'],['T006'])
        self.assertEqual(len(state['evidence']),5)
    def test_resume(self):
        state=c.execute(self.r,'step')
        self.assertEqual(state['eligible'],['T002','T003'])
        state=c.execute(self.r,'run')
        self.assertEqual(state,c.execute(self.r,'run'))
        self.assertEqual(state['status'],'VERIFIED_LOCAL')
        self.assertEqual(len(state['evidence']),9)
        self.assertFalse(state['release_accepted'])
if __name__=='__main__':unittest.main(verbosity=2)
