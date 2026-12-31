import tempfile,unittest,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import documents as doc

class Documents(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()/'Example & Project'
        self.root.mkdir()

    def test_create_and_preserve(self):
        doc.run(self.root,True)
        with self.assertRaisesRegex(ValueError,'draft fields'):
            doc.run(self.root,False)
        for name in doc.FILES:
            path=self.root/'docs'/name
            self.assertIn('Example &amp; Project',path.read_text())
            path.write_text(path.read_text().replace('DRAFT_FIELD','Test'))
        doc.run(self.root,True)
        import product
        plan=self.root/'specs/product-plan.json'
        data=json.loads(plan.read_text())
        data['features'][0]['state']='Proposed'
        data['milestones'][0]['status']='Proposed'
        plan.write_text(json.dumps(data))
        product.refresh(self.root)
        doc.run(self.root,False)

    def test_missing_and_external_content(self):
        with self.assertRaisesRegex(ValueError,'Missing'):
            doc.run(self.root,False)
        doc.run(self.root,True)
        f=self.root/'docs/executive-summary.html'
        f.write_text(f.read_text().replace('id="audience"','')+'<img src="https://example.invalid/a.png">')
        with self.assertRaisesRegex(ValueError,'external.*img') as problem:
            doc.run(self.root,False)
        self.assertIn('missing section audience',str(problem.exception))

    def test_no_linked_output(self):
        (self.root/'docs').symlink_to(self.root.parent,target_is_directory=True)
        with self.assertRaisesRegex(ValueError,'Linked'):
            doc.run(self.root,True)

if __name__=='__main__':unittest.main()
