import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import permit as p
class Policy(unittest.TestCase):
 def test_team(self):
    for r in ('Lens','Scribe','Bastion','Anchor','Atlas','Scout','Forge'):
        self.assertTrue(p.valid(['Compass','Probe','Compass',r,'Compass','Sentinel','Compass']))
 def test_limits(self):
    for specialists in [['Forge'],['Sentinel'],['Probe','Probe'],['Scout','Lens','Atlas','Scribe'],['Probe','Scout','Atlas','Lens','Forge'],['Probe','Sentinel','Lens'],['Owner']]:
        self.assertFalse(p.valid(['Compass']+sum(([r,'Compass'] for r in specialists),[])))
 def test_request(self):
    self.assertEqual(p.parse('T29 Draft tests for coverage.'),('T29','Draft tests for coverage.'))
    for bad in ('../test','T01\nM0-01','T09  ','T01 '+'x'*601,'T01 \u202e'):
        with self.assertRaises(ValueError):p.parse(bad)
if __name__=='__main__':unittest.main()
