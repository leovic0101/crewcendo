import sys,unittest,json,hashlib
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-728'
sys.path.insert(0,str(base/'bin'))
import intake as i
class Tests(unittest.TestCase):
    def test_intake(self):
        goal='ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.'
        def parse(model,task=goal):return i.parse(json.dumps(dict(goal=task,model=model)).encode())
        self.assertEqual(parse("copilot/test"),goal)
        for m in ("other/test","copilot/auto","copilot/"):
            with self.assertRaises(ValueError):parse(m)
        with self.assertRaises(ValueError):parse("copilot/test","M0-03 private")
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
