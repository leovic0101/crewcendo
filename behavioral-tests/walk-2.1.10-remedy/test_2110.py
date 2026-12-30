import unittest, tempfile, shutil,os,sys,json,subprocess,time
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent))
import controller as c, setup2110 as setup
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
        # Only the test process reads historical inputs. Production rejects drift.
        pins=json.loads((setup.HERE/'inputs.json').read_text())
        original_read=c.read
        historical={}
        for name in ('tests/test_m0_docs.py','docs/overview.html','docs/architecture.html','docs/agents/m0-04-remediation.md'):
            path=setup.F/name
            raw=subprocess.check_output(['git','-C',str(setup.F),'show','e73cb62ae81efdddd46ac7e3e362b87f6f023066:'+name])
            self.assertEqual(setup.sha(raw),pins[str(path)])
            historical[path]=raw
        def read_fixture(path,optional=False):
            if path in historical:return historical[path]
            return original_read(path,optional)
        for path,digest in pins.items():
            self.assertEqual(setup.sha(read_fixture(Path(path))),digest,path)
        with patch.object(setup,'sources',return_value=pins):
            self.build=setup.build(base/'trial',root)
        self.patch=patch.multiple(c,read=read_fixture,B=base/'trial/bin',STATE=base/'trial/private',J=d/'handoffs.jsonl',MAP=root/'docs/task-map.html')
        self.patch.start()
        self.calls=[]
    def refresh(self):subprocess.run(self.render,check=True,capture_output=True)
    def tearDown(self):
        c.B.chmod(0o700);self.patch.stop();self.tmp.cleanup()
    def chat(self,m):
        if 'grant' in m:
            g=m['grant'];i=g['index'];self.calls.append(g['role'])
            if g['role']=='Probe':self.assertNotIn('LENS_PRIVATE',m['prompt'])
            text={'Compass':('NEXT Owner\nReturn for human review.' if self.order[i//2]=='Owner' else 'DISPATCH '+self.order[i//2]) if i%2==0 else '', 'Forge':'{"action":"limits","expected":"gate","label":"dash"}','Sentinel':'REVIEW\nStatic only.','Probe':'Independent static review.','Lens':'LENS_PRIVATE observations.'}[g['role']]
            return dict(token=g['token'],model=g['model'],text=text)
        if 'ready' in m:return dict(ok=m['ready'])
        return dict(seen=len(self.calls)-1)
    def runflow(self,order):
        self.order=order
        with patch.object(c,'send',self.chat):c.run('copilot/test',self.build)
    def exercise(self,roles):
        publish=c.publish
        def write(*a):
            result=publish(*a);self.refresh();return result
        with patch.object(c,'publish',write):self.runflow(roles+['Owner'])
        self.assertEqual(self.calls[1::2],roles)
        self.assertEqual(len(set(json.loads(x.read_text())['revision'] for x in c.STATE.glob('receipt*'))),2*len(roles))
        with self.assertRaisesRegex(ValueError,'existing run'):self.runflow([])
    def test_short(self):self.exercise(['Probe','Forge','Sentinel'])
    def test_optional(self):self.exercise(['Lens','Probe','Forge','Sentinel'])
    def test_stale(self):
        wait=c.wait_map
        with patch.object(c,'wait_map',lambda *a:wait(*a,timeout=.25)),self.assertRaisesRegex(ValueError,'timed out'):self.runflow(['Probe'])
        self.assertEqual(self.calls,['Compass'])
    def test_denied(self):
        for dest in ('Owner','Forge','Sentinel','Agent','Probe\nNEXT Lens'):
            with self.assertRaises(ValueError):c.route_choice('DISPATCH '+dest,{})
        for s in ['NEXT Probe\nProbe is blocked','DISPATCH Probe\nWait','DISPATCH Probe if ready','DISPATCH Probe\nDISPATCH Scribe']:
            with self.assertRaises(ValueError):c.route_choice(s,{})
        for route in [['Compass','Probe','Compass','Probe'],['Compass','Sentinel'],['Compass','Forge'],['Compass','Bastion','Lens']]:
            self.assertFalse(c.permit.valid(route))
        with self.assertRaises(ValueError):c.repair.compile_patch({},dict(action='arbitrary',expected='gate',label='dash'))
    def test_timeout(self):
        with patch.object(c.subprocess,'run',side_effect=subprocess.TimeoutExpired('permit',2)),self.assertRaisesRegex(ValueError,'permit timeout'):c.authorize({})
    def test_symlink(self):
        c.J.symlink_to(c.MAP)
        with self.assertRaises(ValueError):self.runflow([])
if __name__=='__main__':unittest.main()
