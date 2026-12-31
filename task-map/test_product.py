import json,sys,unittest,tempfile,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import product,gate,finish
class ProductChecks(unittest.TestCase):
 def setUp(self):
    tmp=tempfile.TemporaryDirectory()
    self.addCleanup(tmp.cleanup)
    self.root=r=Path(tmp.name).resolve()
    product.initialize(r)
    self.plan=product.starter()
    self.plan['milestones'][0]['status']='Current'
    self.f=self.plan['features'][0]
    self.f.update(state='Track',tasks=['demo/T001'],files=['app.txt'],story='</script><img src=x>')
    (r/'specs/demo').mkdir()
    self.task=r/'specs/demo/tasks.md'
    self.task.write_text('- [x] T001 Example [Depends: None]')
    (r/'app.txt').write_text('implementation')
    (r/'docs').mkdir()
    for name in gate.DOCS:
        (r/name).write_text((finish.documents.HERE/Path(name).name).read_text().replace('DRAFT_FIELD','Fixture').replace('PROJECT_NAME','Demo'))
    self.save()
    self.receipt=r/'specs/closure/F1.json'
    self.receipt.parent.mkdir()
    self.record={'basis':gate.basis(r,self.feature()),'blockers':[]}
    for name in gate.CHECKS:
        f='docs/'+name+'.md'
        (r/f).write_text('Synthetic review for '+name)
        self.record[name]=dict(result='pass',summary='Synthetic '+name,reviewer='Fixture',path=f,sha256=gate.filehash(r,f))
 def save(self):(self.root/product.PLAN).write_text(json.dumps(self.plan))
 def write(self):self.receipt.write_text(json.dumps(self.record))
 def feature(self):return product.model(self.root)['features'][0]
 def accepted_fixture(self):
    f='docs/decisions/fixture.md'
    (self.root/f).parent.mkdir()
    (self.root/f).write_text('Synthetic fixture only F1 '+self.record['basis'])
    self.record['acceptance']=dict(result='accepted',by='Synthetic owner',basis=self.record['basis'],path=f,sha256=gate.filehash(self.root,f))
    self.write()
 def test_ready_is_not_done(self):
    self.assertEqual(self.feature()['gate'],'Evidence required')
    self.write()
    finish.check(self.root,'F1',True)
    with self.assertRaises(ValueError):finish.check(self.root,'F1')
    self.accepted_fixture()
    finish.check(self.root,'F1')
    self.assertEqual(self.feature()['status'],'Accepted')
    (self.root/'app.txt').write_text('new implementation')
    self.assertEqual(self.feature()['gate'],'Inputs changed')
    with self.assertRaises(ValueError):finish.check(self.root,'F1')
 def test_evidence(self):
    self.accepted_fixture()
    for x in gate.CHECKS:
        item=self.record.pop(x)
        self.write()
        self.assertNotEqual(self.feature()['status'],'Accepted')
        self.record[x]=item
    self.record['security']['result']='fail';self.write()
    self.assertEqual(self.feature()['gate'],'Check security')
    self.record['security']['result']='pass';self.record['blockers']=['unresolved'];self.write()
    self.assertEqual(self.feature()['gate'],'Open blockers')
    self.record['blockers']=[];self.write()
    (self.root/'docs/tests.md').write_text('changed')
    self.assertEqual(self.feature()['gate'],'Check tests')
 def test_doc_drift_and_task_reopen(self):
    self.accepted_fixture()
    (self.root/gate.DOCS[0]).write_text('old')
    self.assertEqual(self.feature()['gate'],'Inputs changed')
    self.task.write_text('- [ ] T001 Example [Depends: None]')
    self.assertEqual(self.feature()['gate'],'Tasks incomplete')
 def test_graph_and_approval(self):
    for update in [dict(tasks=['bad']),dict(tasks=['demo','demo/T001']),dict(depends=['F1']),dict(depends=['X']),dict(state='Accepted',evidence='pretend')]:
        self.plan['features'][0]=dict(self.f,**update);self.save()
        with self.assertRaises(ValueError):self.feature()
 def test_managed_diagram(self):
    path=self.root/gate.DOCS[0]
    before=gate.basis(self.root,self.feature())
    product.refresh(self.root)
    self.assertEqual(before,gate.basis(self.root,self.feature()))
    saved=path.read_bytes()
    self.assertNotIn(b'</script><img',saved)
    path.write_bytes(saved.replace(b'Feature dependencies',b'Wrong graph'))
    with self.assertRaises(ValueError):product.refresh(self.root,check=True)
    product.refresh(self.root)
    self.assertEqual(path.read_bytes(),saved)
    path.write_bytes(saved.replace(gate.END,b''))
    with self.assertRaises(ValueError):product.refresh(self.root)
 def test_safe_atomic(self):
    product.refresh(self.root)
    f=self.root/'docs/roadmap.html'
    self.assertNotIn('</script><img',f.read_text())
    self.f['name']='Change';self.save()
    with self.assertRaises(ValueError):product.refresh(self.root,True)
    f.write_text('existing human document')
    with self.assertRaises(ValueError):product.refresh(self.root)
    self.assertEqual(f.read_text(),'existing human document')
 def test_invalid_decision_and_link(self):
    self.accepted_fixture()
    self.record['acceptance']['path']='docs/tests.md';self.record['acceptance']['sha256']=gate.filehash(self.root,'docs/tests.md')
    self.write()
    self.assertNotEqual(self.feature()['status'],'Accepted')
    f=self.root/'docs/tests.md';f.unlink();f.symlink_to(self.root/'app.txt')
    with self.assertRaises(ValueError):gate.filehash(self.root,'docs/tests.md')
if __name__=='__main__':unittest.main()
