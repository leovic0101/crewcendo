"""Executable snapshot example with a simulated external checkpoint."""
from copy import deepcopy
from hashlib import sha256
import json, unittest

def root(state):
    h=sha256(b'ForgeMind/DEV/snapshot/v1')
    for name in sorted(state):
        for key,value in sorted(state[name].items()):
            data=json.dumps([name,key,value],separators=(',',':'),sort_keys=True).encode()
            h.update(len(data).to_bytes(8,'big')+data)
    return h.hexdigest()

class State(unittest.TestCase):
    def test_partial_restore(self):
        data=b'synthetic fixture'
        old={'journal':{'head':1},'job':{'revision':1},'acl':{'actor':'A'},
             'deps':{'units':'inch'},'object':{'digest':sha256(data).hexdigest()}}
        new=deepcopy(old)
        new.update(journal={'head':2},job={'revision':2},acl={'actor':'B'},deps={'units':'mm'})
        anchor=root(new)
        def allowed(state,checkpoint,payload=data):
            return checkpoint==root(state) and sha256(payload).hexdigest()==state['object']['digest']
        self.assertTrue(allowed(new,anchor))
        for table in ['job','acl','deps']:
            mixed=deepcopy(new)
            mixed[table]=old[table]
            self.assertEqual(mixed['journal'],new['journal'])
            self.assertFalse(allowed(mixed,anchor))
        self.assertFalse(allowed(new,anchor,b'changed'))
        self.assertFalse(allowed(old,anchor))
        for bad in [root(old),None,'changed']:self.assertFalse(allowed(new,bad))
if __name__=='__main__':unittest.main()
