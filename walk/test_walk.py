import unittest,tempfile,json,sys,subprocess
from pathlib import Path
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import conductor as c

class Workflow(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base=Path(tmp.name).resolve()
        mock=patch.multiple(c,OUT=base/'docs',STATE=base/'state')
        mock.start();self.addCleanup(mock.stop)
        self.f=base/'brief.json'
        self.d=json.loads((c.HERE/'brief.json').read_text())
        self.p,self.s=self.prepare()
    def prepare(self):
        self.f.write_text(json.dumps(self.d))
        return c.run(self.f,'prepare')
    def test_resumption(self):
        self.assertEqual(self.prepare()[1],self.s)
        self.assertIsNone(self.s['choice'])
    def test_changed_page(self):
        self.p.write_text('replacement')
        with self.assertRaises(ValueError):c.run(self.f,'review','A')
    def test_changed_source(self):
        self.d['why']='Edited'
        with self.assertRaises(ValueError):self.prepare()
    def test_revision(self):
        old=self.f.read_bytes()
        self.d['revision']=2
        self.assertNotEqual(self.prepare()[0],self.p)
        self.f.write_bytes(old)
        with self.assertRaises(ValueError):c.run(self.f,'review','B')
    def test_rejection(self):
        c.run(self.f,'review','DECLINE')
        with self.assertRaises(ValueError):c.run(self.f,'review','A')
    def test_competing(self):
        def attempt(letter):
            try:c.run(self.f,'review',letter);return 1
            except ValueError:return 0
        with ThreadPoolExecutor(2) as pool:self.assertEqual(sum(pool.map(attempt,'AB')),1)
    def test_invalid(self):
        for key,value in [('slug','../test'),('sources',[]),('recommend','Z'),('why',''),('hours',[]),('revision',0)]:
            with self.subTest(key=key),self.assertRaises(ValueError):c.render(dict(self.d,**{key:value}))
    def test_citations(self):
        self.d['options'][1][-1]='99'
        with self.assertRaises(ValueError):c.render(self.d)
    def test_source_url(self):
        self.d['sources'][0][2]='javascript:alert(1)'
        with self.assertRaises(ValueError):c.render(self.d)
    def test_escape(self):
        self.d['scenarios'][0][2]='</script><script>alert(1)</script>'
        self.assertEqual(c.render(self.d).count(b'<script>'),1)
    def test_pipe(self):
        import shutil
        copy=self.f.parent/'copy'/'walk'
        shutil.copytree(c.HERE,copy)
        cmd=[sys.executable,'-I','-B',str(copy/'conductor.py')]
        subprocess.run(cmd+['prepare'],capture_output=True,check=True)
        self.assertNotEqual(subprocess.run(cmd+['review'],input=b'B\n',capture_output=True).returncode,0)
        self.assertIn(b'"choice": null',subprocess.check_output(cmd+['status']))
    def test_no_external_assets(self):
        page=self.p.read_text()
        self.assertNotIn(' src=',page)
        self.assertIn("default-src 'none'",page)
        self.assertIn('Read all scenarios',page)
if __name__=='__main__':unittest.main(verbosity=2)
