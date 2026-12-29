"""Process loss either side of a directory move in a private fixture. No real export."""
import html,os,subprocess,sys,tempfile,unittest
from pathlib import Path
from html.parser import HTMLParser

def publish(root,point):
    stage=root/'stage'
    stage.mkdir()
    (root/'intent').write_text('pending')
    (stage/'mesh').write_bytes(b'synthetic')
    (stage/'manifest').write_text('synthetic')
    if point=='after':stage.rename(root/'visible')
    os._exit(39)

class Fixtures(unittest.TestCase):
    def test_publication(self):
        for point in ('before','after'):
            with self.subTest(point=point),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp)
                child=subprocess.run([sys.executable,'-IB',__file__,tmp,point],timeout=6)
                self.assertEqual(child.returncode,39)
                self.assertEqual((root/'intent').read_text(),'pending')
                self.assertEqual((root/'visible').exists(),point=='after')
                self.assertFalse((root/'complete').exists())
                pair=root/('visible' if point=='after' else 'stage')
                self.assertEqual(sorted(p.name for p in pair.iterdir()),['manifest','mesh'])
    def test_inert_display(self):
        from unittest.mock import Mock
        filename='<button>approve</button><script>ignored</script>.stl'
        parser=HTMLParser()
        parser.handle_starttag=Mock()
        parser.handle_data=Mock()
        parser.feed(html.escape(filename))
        parser.close()
        parser.handle_starttag.assert_not_called()
        parser.handle_data.assert_called_once_with(filename)
if __name__=='__main__':
    if len(sys.argv)>1:publish(Path(sys.argv[1]),sys.argv[2])
    else:unittest.main()
