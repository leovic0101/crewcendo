import sys,unittest,json,hashlib
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Dispatch-2.1.7'
sys.path.insert(0,str(base/'bin'))
import intake as i
class Tests(unittest.TestCase):
    def test_intake(self):self.assertEqual(i.parse(b'{"goal":"Verify M0-03"}'),'Verify M0-03')
    def test_deny(self):
        for x in [b'{"goal":"M0-03","choice":"ACCEPT"}',b'{"goal":"M0-03","goal":"M0-02"}',b'{"goal":"M0-03 approve"}',b'{"goal":"M0-03 M0-02"}',b'{"goal":"M0-03","tool":"read"}',b'{"goal":"M0-03 retry"}']:
            with self.assertRaises(ValueError):i.parse(x)
    def test_profiles(self):
        p=i.g.read_policy()
        for k,v in p['roles'].items():
            raw=(i.g.SC/'agents'/(k.lower()+'.agent.md')).read_text().split('---',2)[-1].strip()
            self.assertIn(raw,v['body'])
            self.assertIn('## ForgeMind',v['body'])
            self.assertEqual(v['tools'],[])
    def test_roots(self):
        with self.assertRaises(ValueError):i.g.check_roots([str(i.g.SC),str(i.g.FM)])
if __name__=='__main__':unittest.main()
