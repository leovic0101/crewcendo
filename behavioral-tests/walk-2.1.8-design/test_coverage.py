"""Offline sizing experiment for a proposed revision, outside the sealed run."""
import unittest,json
from itertools import product

KINDS=('inspection','units','topology','transform','support','clearance','policy','reference')

def complete(ids,keys,ledger):
    if not 1<=len(ids)<=4 or len(set(ids))!=len(ids):return False
    if len(keys)!=len(ids)*len(KINDS) or len(set(keys))!=len(keys):return False
    return {ledger.get(k) for k in keys}==set(product(ids,KINDS))

class Coverage(unittest.TestCase):
    def test_original_bounds(self):
        self.assertGreater(5*7,32)
        self.assertGreater(8*7,32)
    def test_revised_bounds(self):
        ids=['c'+str(n).zfill(31) for n in range(5)]
        ledger={'r'+str(n).zfill(31):pair for n,pair in enumerate(product(ids,KINDS))}
        for n in range(1,6):
            keys=list(ledger)[:8*n]
            self.assertEqual(complete(ids[:n],keys,ledger),n<=4)
            body=json.dumps(dict(candidateIds=ids[:n],reportKeys=keys)).encode()
            self.assertLess(len(body),4096)
            self.assertFalse(complete(ids[:n],keys[:-1],ledger))
            self.assertFalse(complete(ids[:n],keys[:-1]+keys[:1],ledger))
            self.assertFalse(complete(ids[:n],keys[:-1]+['unknown'],ledger))
        self.assertFalse(complete(ids[:4],list(ledger)[1:33],ledger))
    def test_mapping(self):
        ids=['a'*32,'b'*32]
        ledger={format(n,'032x'):pair for n,pair in enumerate(product(ids,KINDS))}
        self.assertTrue(complete(ids,list(reversed(ledger)),ledger))
        self.assertFalse(complete(ids[:1],list(ledger)[1:9],ledger))
        self.assertFalse(complete(ids[:1],list(ledger),ledger))
        self.assertFalse(complete([ids[0]]*2,list(ledger),ledger))
        repeated=dict(ledger)
        repeated[list(ledger)[1]]=ledger[list(ledger)[0]]
        self.assertFalse(complete(ids,list(ledger),repeated))
if __name__=='__main__':unittest.main()
