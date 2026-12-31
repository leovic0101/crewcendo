import sys,unittest,subprocess,shutil,tempfile,io,json,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import controller as c,setup2112 as s
from unittest.mock import patch
class Test(unittest.TestCase):
 def setUp(self):
    tmp=tempfile.TemporaryDirectory()
    self.addCleanup(tmp.cleanup)
    base=Path(tmp.name).resolve()
    root=base/'fixture';d=root/'specs/001-local-print'
    for n in ['specs/001-local-print/tasks.md','specs/001-local-print/plan.md','tools/task_map.py','tools/task_map.template.html']:
        (root/n).parent.mkdir(parents=True,exist_ok=True)
        shutil.copy(s.F/n,root/n)
    (root/'docs').mkdir()
    self.refresh=lambda:subprocess.run([c.PY,'-IB',str(root/'tools/task_map.py')],capture_output=True,check=True)
    self.refresh()
    self.build=s.build(base/'test',root)
    self.state=base/'test/private'
    ctx=patch.multiple(c,B=base/'test/bin',STATE=self.state,J=d/'handoffs.jsonl',MAP=root/'docs/task-map.html',send=self.chat)
    ctx.start();self.addCleanup(ctx.stop)
    self.calls=[];self.watch=True
 def chat(self,m):
    if 'grant' in m:
        g=m['grant'];r=g['role'];i=g['index'];self.calls.append(r)
        if r=='Probe':self.assertNotIn('PEER_ONLY',m['prompt'])
        if g['task']=='T29':self.assertNotIn('id="E15"',m['prompt'])
        if r=='Compass':t='DISPATCH '+self.order[i//2] if i//2<len(self.order) else 'NEXT Owner\nHuman decision pending'
        elif r=='Forge':t='APPLY transparent'
        elif r=='Sentinel':
            self.assertIn('ten mutations rejected',m['prompt'])
            t='REVIEW\nNo authority.'
        else:t='PEER_ONLY static result.'
        return dict(model=g['model'],token=g['token'],text=t)
    if 'ready' in m:return dict(ok=m['ready'])
    return dict(seen=len(self.calls)-1)
 def flow(self,line,order):
    self.order=order
    stream=io.TextIOWrapper(io.BytesIO((json.dumps(dict(request=line))+'\n').encode()))
    publish=c.publish
    def record(*a):
        raw=publish(*a)
        if self.watch:self.refresh()
        return raw
    with patch.object(c,'publish',record),patch.object(sys,'stdin',stream):
        c.run('copilot/test',self.build)
 def test_alternate(self):
    self.flow('M0-04 Plan coverage',['Atlas','Probe','Forge','Sentinel'])
    self.assertEqual(len(self.calls),9)
    self.assertEqual(len(list(self.state.glob('*/receipt*'))),8)
 def test_review(self):
    self.flow('M0-04 Verify citations',['Probe','Forge','Sentinel'])
    self.assertEqual(len(self.calls),7)
 def test_held(self):
    for t in ['M0-02','M0-01','UNKNOWN']:
        with self.assertRaises(ValueError):self.flow(t,[])
    self.assertEqual(self.calls,[])
 def test_invalid(self):
    with self.assertRaises(ValueError):self.flow('M0-04',['Forge'])
    self.assertEqual(self.calls,['Compass'])
 def test_bad_choices(self):
    for s in ['APPLY arbitrary','APPLY collapsed extra','APPLY transparent\nAPPLY invisible','APPLY ../other']:
        with self.assertRaises(ValueError):c.repair.choice(s)
    with self.assertRaises(ValueError):c.route_choice('DISPATCH Sentinel',{'Probe':'report'})
    with self.assertRaises(ValueError):self.flow('T29',[])
 def test_replay(self):
    self.flow('M0-04 Example',['Probe','Forge','Sentinel'])
    with self.assertRaisesRegex(ValueError,'locked'):self.flow('M0-04 Example',['Probe','Forge','Sentinel'])
    self.assertEqual(len(self.calls),7)
 def test_context(self):
    data=c.inputs()
    brief=c.brief(data,'Probe',{'Atlas':'INFLUENCE_PROBE'},{'id':'M0-04','refs':'NET-04'})
    self.assertNotIn('INFLUENCE_PROBE',brief)
    self.assertIn('NET-04** Runtime',brief)
    self.assertIn('tests/test_m0_docs.py',brief)
 def test_fail_closed(self):
    for bad in ['DISPATCH Forge','DISPATCH Probe if allowed','DISPATCH Probe\nDISPATCH Lens','NEXT Owner\nok']:
        with self.assertRaises(ValueError):c.route_choice(bad,{})
    with patch.object(c.subprocess,'run',side_effect=subprocess.TimeoutExpired('permit',2)),self.assertRaisesRegex(ValueError,'permit timeout'):c.authorize({})
 def test_expiry_and_tools(self):
    g=dict(index=0,route=['Compass'],model='copilot/test',task='M0-04',tools=[],receipts=0,role='Compass',expires=time.time_ns()+1000000000,**{k:'a'*64 for k in ('input','token','build','run')})
    self.assertTrue(c.permit.authorize(g))
    for changes in [dict(tools=['shell']),dict(expires=0),dict(receipts=1),dict(model='copilot/auto'),dict(task='../bad')]:
        self.assertFalse(c.permit.authorize({**g,**changes}))
 def test_timeout(self):
    with patch.object(c,'authorize',side_effect=ValueError('timeout')),self.assertRaises(ValueError):self.flow('M0-04',[])
    self.assertEqual(self.calls,[])
 def test_no_refresh(self):
    self.watch=False
    wait=c.wait_map
    with patch.object(c,'wait_map',lambda *a:wait(*a,timeout=.1)),self.assertRaisesRegex(ValueError,'timed out'):self.flow('M0-04',['Probe'])
    self.assertEqual(self.calls,['Compass'])
if __name__=='__main__':unittest.main()
