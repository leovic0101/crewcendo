import unittest,sys,tempfile,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import render
from events import apply_events
src='## Phase 1\n- [x] T001 Setup [Depends: None]\n- [ ] T002 Test [Depends: T001]'
event=dict(date='2026-12-29',task='T002',state='blocked',done='</script><img>',evidence='pending',next='Review',**{'from':'Forge','to':'Probe'})
class MapTest(unittest.TestCase):
    def test_graph(self):
        d=render.parse(src)['tasks']
        self.assertEqual(d['T002']['deps'],['T001'])
        self.assertTrue(d['T001']['checked'])
    def test_bad(self):
        for bad in ['T002','T999','T001,T001']:
            with self.assertRaises(ValueError):render.parse(src.replace('Depends: T001','Depends: '+bad))
    def test_control(self):
        d=render.parse(src)
        for bad in [dict(event,state='approved'),dict(event,task='T999'),{},dict(event,next='')]:
            with self.assertRaises(ValueError):apply_events(d,json.dumps(bad))
        apply_events(d,json.dumps(dict(event,state='hold')))
        apply_events(d,json.dumps(dict(event,state='progress')))
        self.assertEqual(d['tasks']['T002']['status'],'Hold')
    def test_refresh(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            for folder in ('one','two'):
                d=root/'specs'/folder
                d.mkdir(parents=True)
                (d/'tasks.md').write_text(src)
            before=render.generate(root)
            render.save(root,before,False)
            (d/'handoffs.jsonl').write_text(json.dumps(event))
            after=render.generate(root)
            self.assertNotEqual(before,after)
            self.assertNotIn(b'</script><img>',after)
            with self.assertRaises(ValueError):render.save(root,after,True)
            render.save(root,after,False)
            render.save(root,after,True)
            (d/'tasks.md').unlink()
            (d/'tasks.md').symlink_to(d.parent/'one/tasks.md')
            with self.assertRaises(ValueError):render.generate(root)
if __name__=="__main__":unittest.main()
