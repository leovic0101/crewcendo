import unittest, tempfile, shutil,os,sys,json,subprocess,time
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent))
import controller as c, setup219 as setup
class Test(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        base=Path(self.tmp.name).resolve()
        root=base/'test'
        d=root/'specs/001-local-print';d.mkdir(parents=True)
        (root/'docs').mkdir()
        (root/'tools').mkdir()
        for f in ['tasks.md','plan.md']:shutil.copy(setup.F/'specs/001-local-print'/f,d/f)
        for f in ['task_map.py','task_map.template.html']:shutil.copy(setup.F/'tools'/f,root/'tools'/f)
        self.render=[c.PY,'-IB',str(root/'tools/task_map.py')]
        self.refresh()
        self.build=setup.build(base/'trial',root)
        self.patch=patch.multiple(c,B=base/'trial/bin',STATE=base/'trial/private',J=d/'handoffs.jsonl',MAP=root/'docs/task-map.html')
        self.patch.start()
        self.calls=[]
    def refresh(self):subprocess.run(self.render,check=True,capture_output=True)
    def tearDown(self):
        c.B.chmod(0o700);self.patch.stop();self.tmp.cleanup()
    def chat(self,m):
        if 'grant' in m:
            g=m['grant'];i=g['index'];self.calls.append(g['role'])
            if i==3:self.assertNotIn('PROBE_SECRET',m['prompt'])
            text=['NEXT Probe','PROBE_SECRET','NEXT Lens','reader checks','NEXT Owner'][i]+'\nstatic review exercise only, never approve.'
            return dict(token=g['token'],model=g['model'],text=text)
        if 'ready' in m:return dict(ok=m['ready'])
        return dict(seen=len(self.calls)-1)
    def runflow(self):
        with patch.object(c,'send',self.chat):c.run('copilot/test',self.build)
    def test_flow(self):
        publish=c.publish
        def write(*a):
            result=publish(*a);self.refresh();return result
        with patch.object(c,'publish',write):self.runflow()
        self.assertEqual(self.calls,c.ROUTE)
        self.assertEqual(len(set(json.loads(x.read_text())['revision'] for x in c.STATE.glob('receipt*'))),4)
        with self.assertRaisesRegex(ValueError,'existing run'):self.runflow()
    def test_stale(self):
        wait=c.wait_map
        with patch.object(c,'wait_map',lambda *a:wait(*a,timeout=.3)),self.assertRaisesRegex(ValueError,'timed out'):self.runflow()
        self.assertEqual(self.calls,['Compass'])
    def test_timeout(self):
        with patch.object(c.subprocess,'run',side_effect=subprocess.TimeoutExpired('permit',2)),self.assertRaisesRegex(ValueError,'permit timeout'):c.authorize({})
    def test_drift(self):
        with patch.object(c,'read',return_value=b'{}') as rd:
            rd.side_effect=[b'{"x":"bad"}',b'change']
            with self.assertRaisesRegex(ValueError,'changed'):c.inputs()
    def test_symlink(self):
        c.J.symlink_to(c.MAP)
        with self.assertRaises(ValueError):self.runflow()
    def test_denied(self):
        for g in [{},dict(role='Scout')]:
            with self.assertRaises(ValueError):c.authorize(g)
        with self.assertRaises(ValueError):c.answer(0,'NEXT Lens\nAn unexpected and unapproved route')
if __name__=='__main__':unittest.main()
