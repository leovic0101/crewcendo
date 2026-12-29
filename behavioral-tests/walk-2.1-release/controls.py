import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path.home()/'Documents/Codex/Walk-Local-2.1.4.1/bin'))
import planner as a,guard as g
class Limits(unittest.TestCase):
 def setUp(self):
    self.d,self.x=a.evidence('71a680e1ec39479595030516fc2c54cc')
    self.rows=[s for s in self.x.splitlines(True) if '→ T001' in s]
 def check(self,x):return a.evaluate('M0-03',self.x,x)[1]
 def test_clean(self):self.assertIsNone(self.check(self.x))
 def test_one(self):
    for row in self.rows:self.assertEqual(self.check(self.x.replace(row,'')),row.split()[1])
 def test_more(self):
    with self.assertRaises(g.Stop):self.check(self.x.replace(self.rows[0],'').replace(self.rows[1],''))
 def test_duplicate(self):
    with self.assertRaises(g.Stop):self.check(self.x+self.rows[0])
 def test_scope(self):
    with self.assertRaises(g.Stop):self.check(self.x.replace('partial','complete'))
 def test_extra(self):
    with self.assertRaises(g.Stop):self.check(self.x+'\nextra')
 def test_filler(self):
    for s in ['HOLD','a long repetitive sentence without any useful evidence']:
        self.assertEqual(a.review_status(dict(result='MATCH',omissionTest=s,coverageRisk=s,independentReplay=s)),'HOLD')
 def test_escape(self):
    with self.assertRaises(g.Stop):a.evidence('../')
if __name__=='__main__':unittest.main()
