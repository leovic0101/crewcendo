import unittest,sys,os,json,shutil,tempfile,time,subprocess
from pathlib import Path
from unittest.mock import patch
V=Path(__file__).resolve().parent
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.18-1805'
sys.path.insert(0,str(H/'bin'))
import controller as c,runner,permit
class Checks(unittest.TestCase):
 def test_baseline_pin(self):
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'baseline.html'
        path.write_bytes(runner.trusted_baseline(H/'bin/baseline.html')+b' ')
        with patch.object(runner,'B',path.parent),patch.object(runner,'assemble',return_value=(b'zip',b'page')),patch.object(runner,'browser') as browser:
            with self.assertRaises(ValueError):runner.package('all',path.parent,'BUILD A B',runner.reviewed('all'))
            browser.assert_not_called()
 def test_synthetic(self):
    rows=json.loads((H/'bin/sample.json').read_text())
    self.assertEqual(len(rows),8)
    self.assertTrue(all(x['task']=='DEMO' and x['evidence'].startswith('Fictional example') for x in rows))
 def test_invalid_rule(self):
    for code in ['alert(1)','window','found;','all | sender','sender()', 'all and incoming or run']:
        with self.assertRaises((ValueError,SyntaxError)):runner.expression(code)
 def test_review_binding(self):
    for k in ('archive_sha256','page_sha256'):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            pins=runner.reviewed('all');pins[k]='0'*64
            with self.assertRaises(ValueError):runner.package('all',root,'BUILD A B',pins)
            self.assertEqual(list(root.iterdir()),[])
 def test_lock(self):
    self.assertFalse(permit.valid(permit.ROUTE+['Forge']))
    self.assertFalse(permit.valid(['Compass','Anchor']))
 def test_approval(self):
    self.assertFalse(c.terminal('NEXT Owner\nAPPROVE'))
    self.assertTrue(c.terminal('NEXT Owner\nREQUEST CHANGES'))
 def test_command(self):
    with self.assertRaises(ValueError):runner.package('all',None,'BUILD A X',{})
    with self.assertRaises(ValueError):runner.execute(None,None,None,'TEST B B')
 def test_mismatch(self):
    with self.assertRaises(ValueError):runner.check(dict(results={'A':runner.EXPECTED,'B':dict(runner.EXPECTED,matrix=47)}))
 def test_tamper(self):
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp).resolve();m=runner.package('all',root,'BUILD A B',runner.reviewed('all'))
        (root/'A'/runner.NAME).write_text('changed')
        with self.assertRaises(ValueError):runner.verify(root,m,'all')
 def test_delivery(self):self.flow(False)
 def test_veto(self):self.flow(True)
 def test_all_vetoes(self):
    for index in range(1,18,2):
        with self.subTest(turn=index):self.flow(True,index)
 def test_synthetic_marker(self):
    from io import TextIOWrapper,BytesIO
    with patch('sys.stdin',TextIOWrapper(BytesIO(b'{"request":"T001 synthetic-private-marker"}'))),patch.object(c,'send') as send:
        with self.assertRaisesRegex(ValueError,'unsupported task'):c.session('copilot/test','a'*64)
        send.assert_not_called()
 def flow(self,veto,index=13):
    line='found && (all || (both && (sender || receiver)) || (outgoing && sender) || (incoming && receiver))'
    pins=json.loads((H/'bin/inputs.json').read_text())
    data={k:Path(k).read_text() for k in pins}
    t=str(c.D/'tasks.md')
    data[t]=data[t].replace('[x] T001','[ ] T001')
    for k,h in pins.items():self.assertEqual(c.sha(data[k].encode()),h)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp).resolve()/'Demo'
        d=root/'specs/028-forgemind-transfer';d.mkdir(parents=True)
        (d/'tasks.md').write_text('- [ ] T001 Independent test [Depends: None]')
        state=root/'private';state.mkdir(mode=0o700)
        plan=c.product.starter();plan['features'][0].update(tasks=[d.name],state='Track')
        (root/'specs/product-plan.json').write_text(json.dumps(plan))
        (root/'docs').mkdir()
        c.render.save(root,c.render.generate(root),False);c.product.refresh(root)
        calls=[]
        def respond(m):
            if 'grant' in m:
                g=m['grant'];i=g['index']
                calls.append(i)
                if i in (5,7):
                    for x in ['peer secret',line,'"rule"','"record"']:self.assertNotIn(x,m['prompt'])
                text=['SUGGEST Forge',line,'SUGGEST Anchor','BUILD B A','SUGGEST Probe','TEST A B','SUGGEST Probe','PASS\nObserved','SUGGEST Atlas','REVIEW\ndesign','SUGGEST Bastion','REVIEW\ncontrols','SUGGEST Sentinel','REVIEW\nTest only','SUGGEST Lens','REVIEW\nUI','SUGGEST Scribe','REVIEW\ndocs','NEXT Owner\nRECOMMEND REVIEW'][i]
                if veto and i==index:text='STOP veto'
                return dict(model=g['model'],token=g['token'],text=text)
            if 'execute' in m:return m
            if 'ready' in m:return dict(ok=m['ready'])
            return dict(seen=len(list(next(state.iterdir()).glob('receipt*')))-1)
        from io import TextIOWrapper,BytesIO
        with patch.multiple(c,OBJECTIVE='peer secret',F=root,STATE=state,J=d/'handoffs.jsonl',MAP=root/'docs/task-map.html',send=respond,inputs=lambda:data),patch('sys.stdin',TextIOWrapper(BytesIO(b'{"request":"T001 peer secret"}\n'))):
            if veto:
                with self.assertRaisesRegex(ValueError,'review stopped'):c.run('copilot/test','b'*64)
                self.assertFalse((next(state.iterdir())/'review.json').exists())
                self.assertEqual(calls,list(range(index+1)))
                self.assertEqual(len(list(next(state.iterdir()).glob('receipt*'))),index)
            else:
                c.run('copilot/test','b'*64)
                run=next(state.iterdir())
                self.assertEqual(len(list(run.glob('receipt*'))),18)
                self.assertEqual(json.loads((run/'review.json').read_text())['state'],'pending human review')
if __name__=='__main__':unittest.main()
