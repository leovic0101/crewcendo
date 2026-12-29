"""Synthetic numeric oracles for M0-02 design. No file parser, worker or export."""
from fractions import Fraction as F
from itertools import product
import unittest

def dimensions(vertices,units,rotation):
    if units not in ('inch','mm') or rotation not in ('base','x','y'):raise ValueError()
    p=[]
    for point in vertices:
        x,y,z=[F(a)*(F(127,5) if units=='inch' else 1) for a in point]
        p.append({'base':(x,y,z),'x':(x,-z,y),'y':(z,y,-x)}[rotation])
    return tuple(max(col)-min(col) for col in zip(*p))
def volume(triangles):
    total=F(0)
    for (a,b,c),(d,e,f),(g,h,i) in triangles:
        total+=F(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g),6)
    return abs(total)
class Geometry(unittest.TestCase):
    def test_cube(self):
        v=list(product([0,20],repeat=3))
        self.assertEqual(dimensions(v,'mm','base'),(20,20,20))
        faces=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
        triangles=[(v[a],v[j],v[k]) for a,b,c,d in faces for j,k in [(b,c),(c,d)]]
        self.assertEqual(volume(triangles),8000)
    def test_transform(self):
        v=list(product([0,1],[0,2],[0,3]))
        self.assertEqual(dimensions(v,'mm','x'),(1,3,2))
        self.assertEqual(dimensions(v,'mm','y'),(3,2,1))
        self.assertEqual(dimensions(v,'inch','base')[0],F(127,5))
        for u,r in [('UNKNOWN','x'),('mm','mirror')]:
            with self.assertRaises(ValueError):dimensions(v,u,r)
        self.assertNotEqual(dimensions(v,'mm','base'),dimensions(v+[(2,0,0)],'mm','base'))
if __name__=='__main__':unittest.main()
