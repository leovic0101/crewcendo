"""Design-level interleavings. This models policy only, without files, devices or ForgeMind mutations."""
from itertools import permutations
import unittest

def replay(events,protected=True):
    revision=1
    pending=False
    validated=False
    published=None
    for event in events:
        if event=='reserve':
            pending=True
        elif event=='units':
            if not (protected and pending):revision+=1
        elif event=='check':
            validated=pending and revision==1
        elif event=='publish':
            if validated and pending:published=revision
        elif event=='finish':
            pending=False
        elif event=='restart':
            validated=False
        elif event=='reconcile':
            pending=False
            validated=False
    return revision,pending,published
class Design(unittest.TestCase):
    def test_before(self):
        self.assertEqual(replay('reserve check units publish finish'.split(),False)[2],2)
    def test_all_orders(self):
        steps=['reserve','check','publish','finish']
        for j in range(5):
            events=steps[:j]+['units']+steps[j:]
            rev,lock,pub=replay(events)
            self.assertEqual(pub,None if j==0 else 1)
            self.assertEqual(rev,2 if j in (0,4) else 1)
            self.assertFalse(lock)
    def test_crash(self):
        for n in range(1,4):
            steps=['reserve','check','publish'][:n]+['restart','units','publish']
            self.assertEqual(replay(steps),(1,True,1 if n==3 else None))
            self.assertEqual(replay(steps+['reconcile','units']),(2,False,1 if n==3 else None))
if __name__=='__main__':unittest.main()
