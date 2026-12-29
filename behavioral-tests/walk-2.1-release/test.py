import sys,unittest,json
from pathlib import Path
base=Path.home()/'Documents/Codex'/('Walk-Local-'+sys.argv.pop())
sys.path.insert(0,str(base/'bin'))
import planner as a,guard as g
class Checks(unittest.TestCase):
 def setUp(self):
    self.p=g.read_policy()
    self.r=g.Session(g.test_host(self.p)).run(g.EXAMPLE)
 def test_package(self):
    for t in g.READY:
        docs=a.package('Review '+t,self.r,self.p,'0'*32)
        for i in g.scope(self.p,t):self.assertIn(i+' →',docs['tasks.md'])
        self.assertEqual(json.loads(docs['review.json'])['decision'],'PENDING')
 def test_injection(self):
    docs=a.package('Review M0-03 <img src=x>',self.r,self.p,'0'*32)
    self.assertNotIn('<img',docs['decision.html'])
 def test_role(self):
    self.r['completed'].reverse()
    with self.assertRaises(g.Stop):a.package(g.EXAMPLE,self.r,self.p,'0'*32)
 def test_path(self):
    with self.assertRaises(g.Stop):a.save('../',{},None)
if __name__=='__main__':unittest.main()
