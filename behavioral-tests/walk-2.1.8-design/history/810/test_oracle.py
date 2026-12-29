"""Synthetic checks after assumed signature verification. No production signing keys."""
from collections import Counter
import unittest
def eligible(left,right,verified,approved,observed):
    return verified and approved is not None and left==right==approved and approved[-1]==observed
def edges(faces):
    order={v:i for i,v in enumerate(sorted(set(x for face in faces for x in face)))}
    return Counter(tuple(sorted((order[a],order[b]))) for f in faces for a,b in zip(f,f[1:]+f[:1]))
class Oracle(unittest.TestCase):
    def test_collusion(self):
        ref=('cube','mm','base',20,8000,'pair')
        forged=('cube','mm','base',21,8000,'pair')
        self.assertTrue(eligible(ref,ref,True,ref,'pair'))
        self.assertFalse(eligible(forged,forged,True,ref,'pair'))
        self.assertFalse(eligible(ref,ref,False,ref,'pair'))
        self.assertFalse(eligible(ref,ref,True,None,'pair'))
        self.assertFalse(eligible(ref,ref,True,ref,'different'))
    def test_vertex(self):
        a,b,c,d=(0,0,0),(0,1,0),(1,0,0),(0,0,1)
        f=[(a,b,c),(a,c,d),(a,d,b),(b,d,c)]
        self.assertEqual(sorted(edges(f).values()),[2]*6)
        f[0]=((-0.,0,0),b,c)
        self.assertEqual(len(edges(f)),6)
        f[0]=((1e-9,0,0),b,c)
        self.assertIn(1,edges(f).values())
if __name__=='__main__':unittest.main()
