import unittest,sys,os,json,shutil,tempfile,time,subprocess
from pathlib import Path
from unittest.mock import patch
V=Path(__file__).resolve().parent
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.16-1603'
sys.path.insert(0,str(H/'bin'))
import controller as c,runner,permit
class Checks(unittest.TestCase):
 def test_order(self):
    for line in ['RUN A A','RUN A B; ls','RUN B A\n','STOP','RUN A B extra']:
        with self.assertRaises(ValueError):runner.order(line)
 def test_isolation(self):
    self.assertEqual(runner.worker(b'if(typeof process!=="undefined"||typeof require!=="undefined"||typeof fetch!=="undefined")throw Error();[0,1,2,3,4,5,true,false]'),[0,1,2,3,4,5,True,False])
    runner.preflight()
    with self.assertRaises((ValueError,subprocess.TimeoutExpired)):runner.worker(b'while(true){}')
 def test_fail_closed(self):
    with patch('runner.preflight',return_value={}),patch('runner.worker',return_value=[x[2] for x in runner.CASES]):
        with self.assertRaises(ValueError):runner.verify(*runner.execute((c.Q/'engine.js').read_bytes(),'RUN B A'))
 def test_inconsistent_repeat(self):
    values=[x[2] for x in runner.CASES]
    with patch('runner.preflight',return_value={}),patch('runner.worker',side_effect=[values,values[::-1]]):
        with self.assertRaises(ValueError):runner.execute((c.Q/'engine.js').read_bytes(),'RUN A B')
 def test_forbidden_interfaces(self):
    for name in ('std','os','fetch','require','process','XMLHttpRequest','WebSocket','Deno','loadScript','Worker'):
        src='if(typeof '+name+'!=="undefined")throw Error();[0,1,2,3,4,5,true,false]'
        self.assertEqual(runner.worker(src.encode()),[0,1,2,3,4,5,True,False])
    for code in [b'[{},1,2,3,4,5,true,false]',b'1',b'[]']:
        with self.assertRaises(ValueError):runner.worker(code)
 def test_boundary(self):
    self.assertFalse(permit.valid(['Compass','Sentinel']))
    self.assertFalse(permit.valid(['Compass','Probe','Compass','Forge']))
    with patch('controller.subprocess.run',side_effect=subprocess.TimeoutExpired('permit',2)):
        with self.assertRaisesRegex(ValueError,'permit timeout'):c.authorize({})
 def test_unexpected_failure(self):
    real=runner.execute
    def injected(engine,cmd,candidate=None):
        if candidate is None:return real(engine,cmd)
        m,label=real(engine,cmd,candidate)
        m['results'][label]['failures'].append(dict(test='locked',expected=0,actual=100))
        return m,label
    with patch('runner.execute',side_effect=injected):
        self.flow(True)
 def test_flow(self):self.flow(False)
 def test_bad_edit(self):
    broken=runner.defect((c.Q/'engine.js').read_bytes())
    for line in ('xp: normalized.length * 99,','xp: normalized.length * 100, alert(1)','xp: normalized.length * 100,\nextra','xp: normalized.length * -1,'):
        with self.assertRaises(ValueError):runner.repair(broken,line)
 def test_failed_retest(self):self.flow('wrong',line='xp: normalized.length * 101,')
 def test_veto(self):self.flow('veto',verdict='STOP unsafe')
 def test_retry(self):
    self.assertFalse(permit.valid(['Compass','Forge','Compass','Forge']))
    self.assertFalse(permit.valid(permit.ROUTE+['Forge']))
 def flow(self,unexpected,line='xp: normalized.length * 100,',verdict='REVIEW\nTest only'):
    pins=json.loads((H/'bin/inputs.json').read_text())
    data={k:Path(k).read_text() for k in pins}
    t=str(c.D/'tasks.md')
    data[t]=data[t].replace('[x] T001','[ ] T001')
    for k,h in pins.items():self.assertEqual(c.sha(data[k].encode()),h)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp).resolve()/'Demo'
        d=root/'specs/026-repair-retest';d.mkdir(parents=True)
        (d/'tasks.md').write_text('- [ ] T001 Independent test [Depends: None]')
        state=root/'private';state.mkdir(mode=0o700)
        plan=c.product.starter();plan['features'][0].update(tasks=[d.name],state='Track')
        (root/'specs/product-plan.json').write_text(json.dumps(plan))
        (root/'docs').mkdir()
        c.render.save(root,c.render.generate(root),False);c.product.refresh(root)
        def respond(m):
            if 'grant' in m:
                g=m['grant'];i=g['index']
                if i in (3,5):
                    self.assertNotIn('peer secret',m['prompt'])
                    self.assertNotIn('"patch"',m['prompt'])
                    self.assertNotIn('"prior"',m['prompt'])
                    self.assertNotIn('normalized.length',m['prompt'])
                text=['DISPATCH Forge',line,'DISPATCH Probe','RUN A B','DISPATCH Probe','PASS A FAIL B\nEvidence','DISPATCH Sentinel',verdict,'NEXT Owner\nRECOMMEND REVIEW'][i]
                return dict(model=g['model'],token=g['token'],text=text)
            if 'execute' in m:return m
            if 'ready' in m:return dict(ok=m['ready'])
            return dict(seen=len(list(next(state.iterdir()).glob('receipt*')))-1)
        from io import TextIOWrapper,BytesIO
        with patch.multiple(c,F=root,STATE=state,J=d/'handoffs.jsonl',MAP=root/'docs/task-map.html',send=respond,inputs=lambda:data),patch('sys.stdin',TextIOWrapper(BytesIO(b'{"request":"T001 peer secret"}\n'))),patch('runner.secrets.choice',return_value='A'):
            if unexpected:
                with self.assertRaises(ValueError):c.run('copilot/test','b'*64)
                run=next(state.iterdir())
                if unexpected is True:self.assertIn('"locked"',(run/'measurements.json').read_text())
                if unexpected=='wrong':self.assertIn('303',(run/'measurements.json').read_text())
                if unexpected=='veto':self.assertIn('STOP',(run/'answer7.json').read_text())
                self.assertEqual(len(list(run.glob('candidate.js'))),1)
                self.assertFalse((run/'review.json').exists())
                return
            c.run('copilot/test','b'*64)
            self.assertEqual(len(list(next(state.iterdir()).glob('receipt*'))),8)
 def test_terminal(self):
     for who in ['Owner','Human']:
         for choice in ['RECOMMEND REVIEW','REQUEST CHANGES']:
             self.assertTrue(c.terminal('NEXT '+who+'\n'+choice))
     for bad in ['NEXT Human\nAPPROVE','NEXT Forge\nRECOMMEND REVIEW','NEXT Owner\nREQUEST CHANGES\nACCEPT']:
         self.assertFalse(c.terminal(bad))
if __name__=='__main__':unittest.main()
