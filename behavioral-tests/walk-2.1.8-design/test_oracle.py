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
    def test_required_reference_facts(self):
        # A fixed synthetic cube example. A match with a truncated oracle is insufficient.
        cube=dict(source='cube',units='mm',transform='identity',algorithm='cube-v1',
                  bounds=(20,20,20),faces=12,components=1,manifold=True,winding=True,
                  intersections=0,complete=True,volume=8000,geometry='fixture-digest')
        def matches(row):
            return type(row) is dict and set(row)==set(cube) and all(
                type(row[k]) is type(v) and row[k]==v for k,v in cube.items())
        self.assertTrue(matches(cube))
        for key in cube:
            reduced=cube.copy()
            del reduced[key]
            self.assertFalse(matches(reduced))
            self.assertFalse(matches(dict(cube,**{key:None})))
        for patch in [dict(unknown=1),dict(components=True),dict(complete=False),dict(volume=7999)]:
            self.assertFalse(matches(dict(cube,**patch)))
if __name__=='__main__':unittest.main()
