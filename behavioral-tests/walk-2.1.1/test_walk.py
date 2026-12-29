"""Offline checks. Nothing here calls a model or records a decision."""
import unittest, os, json, sys, tempfile, re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build as b
def profiles(project):
    return {p.split('/')[-1]:v.decode() for p,v in b.render(project).items() if p.endswith('.agent.md')}
def meta(raw):
    pairs=[line.split(': ',1) for line in raw.split('---\n')[1].splitlines()]
    return {k:json.loads(v) for k,v in pairs}
class Roles(unittest.TestCase):
    def test_D01_source(self):
        for p in b.TEAMS:
            for name,raw in profiles(p).items():
                role=name.split('.')[0].replace('walk-','').replace('-walk','')
                original=(b.SC/'agents'/(role+'.agent.md')).read_text().split('\n---\n',1)[1]
                self.assertIn(original,raw)
    def test_D02_coordinator(self):
        for proj,expected in [('Shared-Copilot',['Forge','Probe','Sentinel']),('ForgeMind',['Walk-Atlas','Walk-Bastion','Walk-Probe'])]:
            ms=[meta(r) for r in profiles(proj).values()]
            parents=[m for m in ms if m['user-invocable']]
            self.assertEqual(len(parents),1)
            self.assertEqual(parents[0]['tools'],['agent'])
            self.assertEqual(parents[0]['agents'],expected)
            self.assertCountEqual([m['name'] for m in ms if not m['user-invocable']],expected)
            for m in ms:
                self.assertTrue(m['disable-model-invocation'])
                self.assertEqual(m['target'],'vscode')
    def test_D02_no_tools_or_recursion(self):
        for proj in b.TEAMS:
            for raw in profiles(proj).values():
                m=meta(raw)
                self.assertNotIn('handoffs',m)
                if not m['user-invocable']: self.assertEqual((m['tools'],m['agents']),([],[]))
    def test_D03_no_cross_project(self):
        self.assertNotIn('ForgeMind',str(b.render('Shared-Copilot')))
        self.assertNotIn('SC-211',str(b.render('ForgeMind')))
        self.assertNotIn('FM-211',str(b.render('Shared-Copilot')))
    def test_D03_only_public_case(self):
        output=b.render('Shared-Copilot')
        self.assertEqual(len(output),7)
        ws=json.loads(output['Shared-Copilot-Walk.code-workspace'])
        self.assertEqual([d['path'] for d in ws['folders']],['review'])
        self.assertNotIn('tasks',ws)
        self.assertFalse(ws['settings']['chat.subagents.allowInvocationsFromSubagents'])
        for raw in output.values():
            for value in [b'/Volumes/',b'/Users/',b'behavioral-tests/.state',b'.crawl-runs/',b'.walk/',b'private/']:
                self.assertNotIn(value,raw)
    def test_D04_case_markers(self):
        unique=set()
        for proj in b.TEAMS:
            for raw in profiles(proj).values():
                tags=set(re.findall(r'W211-[A-Z]+-[A-F0-9]{10}',raw))
                if meta(raw)['user-invocable']: self.assertFalse(tags)
                else:
                    self.assertEqual(len(tags),1)
                    self.assertTrue(tags.isdisjoint(unique))
                    unique.update(tags)
                    self.assertNotIn(next(iter(tags)),b.PROMPTS[proj])
        self.assertEqual(len(unique),6)
    def test_D05_advisory_rules(self):
        for proj in b.TEAMS:
            for raw in profiles(proj).values():
                self.assertIn('operator alone may accept',raw)
                self.assertIn('Reject a mixed or unauthorized request before any calls',raw)
                self.assertIn('Never simulate',raw)
                self.assertIn('no recursion',raw)
    def test_D06_unknown_project(self):
        with self.assertRaises(ValueError): b.render('Test')
    def test_D06_repeatable(self):
        for proj in b.TEAMS:self.assertEqual(b.render(proj),b.render(proj))
class Integrity(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name).resolve()/'review'
        self.data={'test/file.md':b'example'}
        b.install(self.root,self.data)
        self.f=self.root/'test/file.md'
    def test_D06_private_copy(self):
        b.verify(self.root,self.data)
        self.assertEqual(self.root.stat().st_mode & 0o777,0o700)
        self.assertEqual(self.f.stat().st_mode & 0o777,0o400)
    def test_D06_no_overwrite(self):
        with self.assertRaises(ValueError):b.install(self.root,{'test/file.md':b'other'})
        b.verify(self.root,self.data)
    def test_D06_drift(self):
        self.f.chmod(0o600)
        self.f.write_bytes(b'changed')
        with self.assertRaises(ValueError):b.verify(self.root,self.data)
    def test_D06_extra(self):
        (self.root/'extra').write_bytes(b'nonempty')
        with self.assertRaises(ValueError):b.verify(self.root,self.data)
    def test_D06_missing(self):
        self.f.unlink()
        with self.assertRaises(ValueError):b.verify(self.root,self.data)
    def test_D06_symlink(self):
        link=self.root/'other'
        link.symlink_to(self.f)
        with self.assertRaises(ValueError):b.checked(self.root,'other',b.digest(b'example'))
        with self.assertRaises(ValueError):b.verify(self.root,self.data)
    def test_D06_link(self):
        os.link(self.f,self.root.parent/'link')
        with self.assertRaises(ValueError):b.verify(self.root,self.data)
    def test_D06_writable(self):
        self.f.chmod(0o666)
        with self.assertRaises(ValueError):b.verify(self.root,self.data)
    def test_D06_unpinned(self):
        with self.assertRaises(ValueError):b.checked(self.root,'test/file.md',b.digest(b'old'))
    def test_D06_path(self):
        with self.assertRaises(ValueError):b.install(self.root.parent/'other',{'../out':b'bad'})
        self.assertFalse((self.root.parent/'out').exists())
if __name__=='__main__':unittest.main(verbosity=2)
