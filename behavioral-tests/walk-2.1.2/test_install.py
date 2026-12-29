import unittest,sys,tempfile,os,json,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import walk as w
class Configuration(unittest.TestCase):
    def setUp(self):
        self.profiles=w.render()
        self.data=w.inputs()
    def test_01_reviewed_tasks(self):
        packet=w.packet(self.data)
        self.assertEqual(set(re.findall(r'^([A-Z0-9-]+).*? — ',packet,re.M)),set(w.READY))
        self.assertNotRegex(packet,r'/Volumes/|/Users/|[A-Za-z]+-Mac-mini|M0-D[1-4]|\.state/')
        for r in w.SKILLS:self.assertNotRegex(packet,r'\b'+r+r'\b')
        self.assertEqual(len(re.findall(r'^M0-\w+ [A-Z]+-\d+[^—\n]*$',packet,re.M)),23)
    def test_01_shifted_authorization(self):
        k=w.SPECS+'tasks.md'
        self.data[k]=self.data[k].replace('may start now','must wait')
        with self.assertRaises(ValueError):w.packet(self.data)
    def test_01_exact_roles(self):
        for name in ('Compass',*w.SKILLS):
            expected=self.data['agents/'+name.lower()+'.agent.md'].split('\n---\n',1)[1]
            raw=self.profiles['compass-walk.agent.md' if name=='Compass' else 'walk-'+name.lower()+'.agent.md'].decode()
            self.assertIn(expected,raw)
            self.assertIn(self.data['forgemind/.github/role-guides/'+name.lower()+'.md'],raw)
    def test_02_distinct_pool(self):
        self.assertEqual(len(set(w.TEAM)),9)
        self.assertEqual(len(self.profiles),10)
        parent=self.profiles['compass-walk.agent.md'].decode()
        self.assertNotIn('W212-',parent)
        self.assertNotIn('M0-',w.LEAD)
        self.assertNotIn('M0-',w.BASE)
    def test_02_05_profiles(self):
        for n,r in self.profiles.items():
            m={k:json.loads(v) for k,v in (line.split(': ',1) for line in r.decode().split('---\n')[1].splitlines())}
            lead=n.startswith('compass')
            self.assertEqual(m['user-invocable'],lead)
            self.assertFalse('handoffs' in m)
            self.assertEqual(m['tools'],['agent'] if lead else [])
            self.assertEqual(m['agents'],w.TEAM if lead else [])
            self.assertTrue(m['disable-model-invocation'])
            self.assertEqual(m['target'],'vscode')
    def test_03_worker_markers(self):
        marks=re.findall(rb'W212-[A-Z]+-[A-F0-9]{10}',b''.join(self.profiles.values()))
        self.assertEqual(len(set(marks)),9)
        self.assertEqual(len(marks),9)
    def test_06_rollback(self):
        after=w.WS.read_bytes()
        before=w.change(after,'restore')
        self.assertEqual(w.change(before,'enable'),after)
        for x in (before,after):
            a=json.loads(x)['settings']['chat.agentFilesLocations']
            self.assertTrue(a['.github/agents'] and a['../shared-copilot/agents'])
    def test_06_workspace_drift(self):
        with self.assertRaises(ValueError):w.change(w.WS.read_bytes()+b' ','restore')
class Files(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.path=Path(d.name).resolve()/'out'
        self.data={'sample.md':b'test'}
        w.install(self.path,self.data)
        self.f=self.path/'sample.md'
    def test_regular(self):self.assertTrue(w.verify(self.path,self.data))
    def test_extra(self):
        (self.path/'another').write_text('extra')
        with self.assertRaises(ValueError):w.verify(self.path,self.data)
    def test_no_replace(self):
        with self.assertRaises(ValueError):w.install(self.path,self.data)
    def test_wrong_input(self):
        with self.assertRaises(ValueError):w.safe(self.path,self.f.name,'0'*64)
    def test_symbolic(self):
        self.f.rename(self.path.parent/'outside')
        self.f.symlink_to(self.path.parent/'outside')
        with self.assertRaises(ValueError):w.verify(self.path,self.data)
    def test_link(self):
        os.link(self.f,self.path.parent/'outside')
        with self.assertRaises(ValueError):w.verify(self.path,self.data)
    def test_revision(self):
        self.f.chmod(0o600);self.f.write_bytes(b'changed');self.f.chmod(0o400)
        with self.assertRaises(ValueError):w.verify(self.path,self.data)
    def test_mode(self):
        self.f.chmod(0o600)
        with self.assertRaises(ValueError):w.verify(self.path,self.data)
if __name__=='__main__':unittest.main(verbosity=2)
