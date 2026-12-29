import os,sys,unittest,json,time,copy,re
from pathlib import Path
from unittest.mock import patch
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.8-815'
os.chdir(base/'bin');sys.path.insert(0,os.getcwd())
import intake as i,permit
g,c,b,f=i.g,i.c,i.b,i.f
roots=[str(g.FM),str(g.SC)]
def sample(s,name='value'):
    if s['type']=='object':return {k:sample(v,k) for k,v in s['properties'].items()}
    return s.get('enum',['UNKNOWN example '+name])[0]
class Checks(unittest.TestCase):
 def setUp(self):
    self.p=g.preflight(roots);self.a=[sample(s) for s in f.schemas]
    self.job=type('Job',(),dict(key='a'*32))
    self.ctl=b.Controller(self.job,'live')
    self.body=f.request(self.p,0,[],'copilot/test')
    self.req=dict(role='Compass',stage='plan',tools=[],bodyHash=c.digest(self.body))
 def test_schema(self):
    for i,a in enumerate(self.a):f.validate(a,f.schemas[i])
    self.assertFalse(f.blocks(self.a))
    for i,x in enumerate(self.a):
        x['approve']=True
        with self.assertRaises(g.Stop):f.validate(x,f.schemas[i])
 def test_missing(self):
    for k in f.RISKS:
        a=copy.deepcopy(self.a);del a[1]['tests'][k]
        with self.assertRaises(g.Stop):f.validate(a[1],f.schemas[1])
 def test_hold(self):
    for i in range(1,6):
        a=copy.deepcopy(self.a);a[i]['status' if i<4 else 'disposition']='HOLD'
        self.assertTrue(f.blocks(a))
 def test_isolation(self):
    a=self.a
    for i,(role,stage) in enumerate(f.ROUTE):
        body=f.request(self.p,i,a[:i],'copilot/test')
        self.assertIn(self.p['roles'][role]['body'],body['messages'][0]['content'])
        packet=g.decode(body['messages'][1]['content'])
        self.assertEqual('proposals' in packet,i>=3)
        if i>=3:self.assertEqual(list(sorted(packet['proposals'])),sorted(r for r,_ in f.ROUTE[1:i]))
        self.assertNotIn('tools',body)
        self.assertFalse(re.search(r'/Users/|/Volumes/|https?://',g.encode(body).decode()))
 def test_goals(self):
    for data in [b'{"goal":"M0-02","model":"copilot/auto"}',b'{"goal":"M0-02","model":"copilot/test","choice":"ACCEPT"}',b'{"goal":"M0-03","model":"copilot/test"}',b'{"goal":"M0-02","goal":"M0-02","model":"copilot/test"}']:
        with self.assertRaises(g.Stop):i.parse(data)
 def test_closed(self):
    with patch.object(b,'available',return_value=False):
        with self.assertRaises(g.Stop):self.ctl.prepare(self.req)
    with self.assertRaises(g.Stop):self.ctl.prepare(self.req)
 def test_grants(self):
    with patch.object(b,'available',return_value=True):
        self.ctl.prepare(self.req);grant=self.req['authorization']
        for v in [dict(tools=['read']),dict(task='M0-03'),dict(role='Atlas'),dict(expires=0),dict(ordinal=1)]:
            self.assertFalse(permit.valid(dict(grant,**v)))
        self.ctl.consume(self.body)
        with self.assertRaises(g.Stop):self.ctl.consume(self.body)
 def test_revocation(self):
    with patch.object(b,'available',side_effect=[True,False]):
        self.ctl.prepare(self.req)
        with self.assertRaises(g.Stop):self.ctl.consume(self.body)
 def test_timeout(self):
    self.ctl.mode='timeout'
    with patch.object(b,'available',return_value=True):
        with self.assertRaisesRegex(g.Stop,'timed out'):self.ctl.prepare(self.req)
    self.assertEqual(self.ctl.seq,0)
 def test_wrong_route(self):
    with self.assertRaises(g.Stop):self.ctl.prepare(dict(self.req,role='Sentinel'))
 def test_component_names(self):
    for name in ['Core','Ops','UI']:
        f.validate(name,f.schemas[2]['properties']['controls']['properties']['host']['properties']['owner'])
    with self.assertRaises(g.Stop):f.validate('',f.text())
 def test_stage_boundary(self):
    for j in range(6):
        self.assertIn('Implementation is independently BLOCKED', f.request(self.p,j,self.a[:j],'copilot/test')['messages'][1]['content'])
 def test_shared_baseline(self):
    for i in range(6):
        packet=g.decode(f.request(self.p,i,self.a[:i],'copilot/test')['messages'][1]['content'])
        self.assertEqual(packet['proposedContract'],f.evidence(self.a)['m0-adr-proposals.md'])
        for phrase in ['Compromised fixture signer','Independent copies remain readable','SEC-01 review register','golden fixture record','canonical triangle multisets','independent authority process','withdrawal journal','single-use random nonce','default-deny process policy','rationale is optional','exclusive flock','writer epoch','revoke before commit','process-exclusive lease','BEGIN IMMEDIATE','UNKNOWN_OUTCOME','SQLite write transaction','Never automatically resend','No output directory','exactly eight per candidate','No acceptance writer','separate authenticated monotonic anchor','candidateIds','expectedRevision']:
            self.assertIn(phrase,packet['proposedContract'])
 def test_blocking_finding(self):
    self.a[4]['finding']='HOLD: unresolved'
    self.assertTrue(f.blocks(self.a))
 def test_drift(self):
    with patch.object(g,'PINS','x'):
        with self.assertRaises(g.Stop):g.preflight(roots)
 def test_prompt(self):
    for role in set(k for k,_ in f.ROUTE):
        guide=(g.FM/'.github/role-guides'/(role.lower()+'.md')).read_text().strip()
        self.assertIn(guide,self.p['roles'][role]['body'])
        profile=(g.SC/'agents'/(role.lower()+'.agent.md')).read_text().split('---',2)[2].strip()
        self.assertIn(profile,self.p['roles'][role]['body'])
if __name__=='__main__':unittest.main()
