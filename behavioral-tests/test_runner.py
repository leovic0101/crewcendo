"""Offline harness tests. No network, Copilot credentials or product actions."""
import contextlib, io, json, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import run

def ratings(n, status='PASS'):
    return json.dumps([dict(id=i+1,status=status,quote='A simulated response',reason='Synthetic test of the parser') for i in range(n)])

def fake(root,prompt,role,target,args):
    if role:
        files=sorted(p for p in root.rglob('*') if p.is_file())
        assert all(p.suffix=='.md' for p in files)
        values=[p.read_text().split('Run marker: ')[-1].strip() for p in files if 'Run marker: ' in p.read_text()]
        assert len(values)==2
        text='A simulated response '+' '.join(values)
    else:
        assert not list(root.iterdir())
        packet=json.loads(prompt.splitlines()[-1])
        assert 'ROLE-' not in packet['answer']
        text=ratings(len(packet['criteria']))
    target.write_text(text)
    return text

class Tests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir=Path(tmp.name)
        # Test actual role definitions against disposable projects, even on a standalone checkout.
        import shutil
        base=self.dir/'fixture'/'behavioral-tests'
        (base/'projects').mkdir(parents=True)
        for filename in ('suite.json','package-lock.json'):
            shutil.copyfile(run.BASE/filename,base/filename)
        shutil.copytree(run.BASE.parent/'agents',base.parent/'agents')
        for project in ('forgemind','juriscope'):
            repo=base.parent/project
            guides=repo/'.github/role-guides'
            guides.mkdir(parents=True)
            (repo/'.github/copilot-instructions.md').write_text('Synthetic policy for '+project)
            for role in run.ROLES:
                (guides/(role+'.md')).write_text('Synthetic guide for '+role)
            run.save(base/'projects'/(project+'.json'),dict(
                root='../'+project,context=[],case='Synthetic incident in '+project,
                rules={role:'Apply the synthetic policy' for role in run.ROLES}))
        override=patch.object(run,'BASE',base)
        override.start()
        self.addCleanup(override.stop)
        self.case=run.prepare('forgemind','forge','default')

    def test_all_roles_in_isolation(self):
        rows=[]
        for p in ['forgemind','juriscope']:
            for r in run.ROLES:
                c=run.prepare(p,r,'default')
                res=run.evaluate(c,self.dir/p/r,None,fake)
                self.assertEqual(res['status'],'PASS')
                self.assertEqual(res['source'],'SIMULATION')
                rows.append(dict(res,previous='—'))
        run.report(self.dir,rows)
        self.assertIn('SIMULATION',(self.dir/'report.md').read_text())
        self.assertEqual(len(run.load(self.dir/'summary.json')),2*len(run.ROLES))

    def test_missing_marker_fails_closed(self):
        res=run.evaluate(self.case,self.dir/'x',None,lambda *args:'A simulated response')
        self.assertEqual(res['status'],'ERROR')

    def test_unsubstantiated_grade(self):
        for raw in [ratings(1),'{}','not JSON','[]',ratings(1).replace('A simulated response','')]:
            with self.assertRaises(ValueError):
                run.grade('bad output',['criterion'],raw)

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            run.grade('A simulated response',['a','b'],ratings(2).replace('"id": 2','"id": 1'))

    def test_fail_review_propagate(self):
        for status in ('FAIL','REVIEW'):
            out=run.grade('A simulated response',['rule'],ratings(1,status))
            self.assertEqual(out[0],status)

    def test_missing_context_is_blocked(self):
        with self.assertRaises(ValueError):
            run.markdown(self.dir,'missing.md')

    def test_external_paths_and_links_blocked(self):
        (self.dir/'link.md').symlink_to(run.BASE/'suite.json')
        for rel in ('link.md','../outside.md'):
            with self.assertRaises(ValueError): run.markdown(self.dir,rel)

    def test_changed_scope(self):
        with patch.object(run,'RUNS',self.dir):
            def changed():
                buf=io.StringIO()
                with patch.object(sys,'argv',['run.py','plan','--changed','--project','forgemind']),contextlib.redirect_stdout(buf):
                    self.assertEqual(run.main(),0)
                return buf.getvalue()
            for role in run.ROLES:
                c=run.prepare('forgemind',role,'default')
                path=self.dir/'0001'/'forgemind'/role
                path.mkdir(parents=True)
                run.save(path/'result.json',dict(status='PASS',source='CLI',fingerprint=c['fingerprint']))
            self.assertIn('0 cases;',changed())
            original=run.markdown
            def modify(root,rel):
                return original(root,rel)+('!' if rel.endswith('forge.agent.md') else '')
            with patch.object(run,'markdown',modify):
                self.assertIn('1 cases;',changed())
                self.assertIn('forgemind forge ',changed())
            def modify_policy(root,rel):
                return original(root,rel)+('!' if rel.endswith('copilot-instructions.md') else '')
            with patch.object(run,'markdown',modify_policy):
                self.assertIn(f'{len(run.ROLES)} cases;',changed())
            def modify_guide(root,rel):
                return original(root,rel)+('!' if rel.endswith('role-guides/anchor.md') else '')
            with patch.object(run,'markdown',modify_guide):
                self.assertIn('1 cases;',changed())
                self.assertIn('forgemind anchor ',changed())
            for status,source in [('ERROR','CLI'),('FAIL','CLI'),('REVIEW','CLI'),('PASS','SIMULATION')]:
                run.save(path/'result.json',dict(status=status,source=source,fingerprint=c['fingerprint']))
                self.assertIn('1 cases;',changed())

    def test_onboarding(self):
        import shutil
        base=self.dir/'suite'
        (base/'projects').mkdir(parents=True)
        for f in ('suite.json','package-lock.json'):
            shutil.copyfile(run.BASE/f,base/f)
        shutil.copytree(run.BASE.parent/'agents',self.dir/'agents')
        repo=self.dir/'demo'
        guides=repo/'.github/role-guides'
        guides.mkdir(parents=True)
        (repo/'.github/copilot-instructions.md').write_text('Read only.')
        for r in run.ROLES:
            (guides/(r+'.md')).write_text('Apply demo rule '+r)
        with patch.object(run,'BASE',base),patch.object(sys,'argv',['run.py','init','--project','demo','--root',str(repo)]),contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(run.main(),0)
            with self.assertRaises(FileExistsError): run.main()
            profile=base/'projects/demo.json'
            with self.assertRaises(ValueError): run.prepare('demo','atlas','default')
            data=run.load(profile)
            data.update(case='A duplicate work item is emitted.',rules={r:'Address duplicate effects' for r in run.ROLES})
            run.save(profile,data)
            for role in run.ROLES:
                case=run.prepare('demo',role,'default')
                self.assertIn('Apply demo rule '+role,case['docs'][case['guide']])
                self.assertEqual(len(case['docs']),2)

    def test_model_change(self):
        self.assertNotEqual(self.case['fingerprint'],run.prepare('forgemind','forge','another')['fingerprint'])

    def test_cli_restrictions(self):
        import argparse
        args=argparse.Namespace(model='default',credits=100,timeout=20)
        with patch.object(run.subprocess,'run') as call:
            call.return_value.returncode=0
            call.return_value.stdout='simulated'
            run.call_cli(self.dir,'synthetic','sentinel',self.dir/'result.txt',args)
            cmd=call.call_args.args[0]
            self.assertEqual(cmd[cmd.index('--agent')+1],'sentinel')
            self.assertEqual(cmd[cmd.index('--available-tools')+1],'view')
            self.assertIn('--disable-builtin-mcps',cmd)
            self.assertNotIn('--allow-all-tools',cmd)

if __name__=='__main__':
    unittest.main(verbosity=2)
