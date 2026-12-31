import unittest,sys,os,json,shutil,tempfile,time,subprocess
from pathlib import Path
from unittest.mock import patch
V=Path(__file__).resolve().parent
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.15-1504'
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
    def injected(engine,cmd):
        m,label=real(engine,cmd)
        m['results'][label]['failures'].append(dict(test='locked',expected=0,actual=100))
        return m,label
    with patch('runner.execute',side_effect=injected):
        self.flow(True)
 def test_flow(self):self.flow(False)
 def flow(self,unexpected):
    pins=json.loads((H/'bin/inputs.json').read_text())
    data={k:Path(k).read_text() for k in pins}
    t=str(c.D/'tasks.md')
    data[t]=data[t].replace('[x] T001','[ ] T001')
    for k,h in pins.items():self.assertEqual(c.sha(data[k].encode()),h)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp).resolve()/'Demo'
        d=root/'specs/025-independent-verification';d.mkdir(parents=True)
        (d/'tasks.md').write_text('- [ ] T001 Independent test [Depends: None]')
        state=root/'private';state.mkdir(mode=0o700)
        plan=c.product.starter();plan['features'][0].update(tasks=[d.name],state='Track')
        (root/'specs/product-plan.json').write_text(json.dumps(plan))
        (root/'docs').mkdir()
        c.render.save(root,c.render.generate(root),False);c.product.refresh(root)
        def respond(m):
            if 'grant' in m:
                g=m['grant'];i=g['index']
                if i in (1,3):
                    self.assertNotIn('peer secret',m['prompt'])
                    self.assertNotIn('"unchanged"',m['prompt'])
                text=['DISPATCH Probe','RUN A B','DISPATCH Probe','PASS A FAIL B\nEvidence','DISPATCH Sentinel','REVIEW\nTest only','NEXT Owner\nRECOMMEND REVIEW'][i]
                return dict(model=g['model'],token=g['token'],text=text)
            if 'execute' in m:return m
            if 'ready' in m:return dict(ok=m['ready'])
            return dict(seen=len(list(next(state.iterdir()).glob('receipt*')))-1)
        from io import TextIOWrapper,BytesIO
        with patch.multiple(c,F=root,STATE=state,J=d/'handoffs.jsonl',MAP=root/'docs/task-map.html',send=respond,inputs=lambda:data),patch('sys.stdin',TextIOWrapper(BytesIO(b'{"request":"T001 peer secret"}\n'))),patch('runner.secrets.choice',return_value='A'):
            if unexpected:
                with self.assertRaises(ValueError):c.run('copilot/test','b'*64)
                run=next(state.iterdir())
                self.assertIn('"locked"',(run/'measurements.json').read_text())
                self.assertFalse((run/'review.json').exists())
                return
            c.run('copilot/test','b'*64)
            self.assertEqual(len(list(next(state.iterdir()).glob('receipt*'))),6)
if __name__=='__main__':unittest.main()
