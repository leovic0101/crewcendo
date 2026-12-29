from pathlib import Path
import unittest,sys
sys.path.insert(0,str(Path.home()/'Documents/Codex/Walk-Local-2.1.4.12/bin'))
from source import withhold
class Review(unittest.TestCase):
    good=dict(disposition='REVIEW',blockingEvidence='NONE',correctness='Inspect the outcome on an invalid fixture.',architecture='Check the returned dictionary still preserves callers.',coverage='Repeat on all currently valid guide entries.')
    def test_valid(self):self.assertFalse(withhold(self.good))
    def test_hold(self):self.assertTrue(withhold(dict(self.good,disposition='HOLD')))
    def test_conflict(self):self.assertTrue(withhold(dict(self.good,blockingEvidence='contradiction')))
    def test_negation(self):self.assertTrue(withhold(dict(self.good,coverage='Block this change because the test failed.')))
    def test_filler(self):self.assertTrue(withhold(dict(self.good,coverage='HOLD')))
    def test_duplicate(self):self.assertTrue(withhold(dict(self.good,coverage=self.good['architecture'])))
    def test_oversize(self):self.assertTrue(withhold(dict(self.good,coverage='issue '*51)))
if __name__=='__main__':unittest.main()
