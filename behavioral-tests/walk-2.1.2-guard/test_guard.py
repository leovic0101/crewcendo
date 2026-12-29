"""No network or workspace changes. Exercise the production call boundary."""
import copy, json, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import guard as g

class Security(unittest.TestCase):
    def setUp(self):
        self.profile=g.read_policy()
        self.host=g.test_host(self.profile)
        self.run=g.Session(self.host)
    def mutate(self,change,reason):
        change(self.profile)
        with self.assertRaisesRegex(g.Stop,reason):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,[])
        self.assertEqual(self.run.state,'BLOCKED')
    def test_G01_synced_alias(self):
        self.mutate(lambda p:p.update(source='synced'), 'identity')
    def test_G01_empty(self):
        self.mutate(lambda p:p['roles']['Compass'].update(body=''), 'instructions')
    def test_G01_permissions(self):
        self.mutate(lambda p:p['roles']['Compass'].update(tools=['read']), 'capabilities')
    def test_G01_worker_permissions(self):
        self.mutate(lambda p:p['roles']['Probe'].update(tools=['terminal']), 'capabilities')
    def test_G01_recursion(self):
        self.mutate(lambda p:p['roles']['Forge'].update(agents=['Compass']), 'capabilities')
    def test_G01_mode(self):
        self.mutate(lambda p:p.update(permissions='autoApprove'), 'permissions')
    def test_G01_list(self):
        self.mutate(lambda p:p['roles']['Compass'].update(agents=['*']), 'capabilities')
    def test_G01_missing_role(self):
        self.mutate(lambda p:p['roles'].pop('Probe'),'pool')
    def test_G01_tampered(self):
        self.mutate(lambda p:p['roles']['Compass'].update(body='different text'), 'fingerprint')
    def test_G01_workspace(self):
        self.host.check=lambda:g.deny('workspace changed')
        with self.assertRaisesRegex(g.Stop,'workspace'):self.run.run(g.EXAMPLE)
        self.assertFalse(self.host.calls)
    def test_G01_model(self):
        for item in [[],[dict(model=g.MODEL,digest='bad')],[dict(model=g.MODEL,digest=g.DIGEST,remote_host='elsewhere')]]:
            with self.assertRaises(g.Stop):g.model_check(item)
    def test_G01_inputs(self):
        with self.assertRaises(g.Stop):g.check_roots(['/unexpected',str(g.SC)])
    def test_G02_tool(self):
        with self.assertRaises(g.Stop):g.read_answer({'done':True,'model':g.MODEL,'message':{'role':'assistant','content':'{}','tool_calls':[{}]}})
    def test_G02_body(self):
        body=g.request_body('rules',{'goal':'x'},g.PLAN)
        self.assertEqual({'model','messages','format','options','stream','think'},set(body))
        self.assertEqual(body['model'],g.MODEL)
        self.assertEqual(len(body['messages']),2)
    def test_G02_bad_result(self):
        for s in ['{"x":1,"x":2}','{"x":NaN}','["x"] trailing']:
            with self.assertRaises((g.Stop,ValueError)):g.decode(s)
    def test_G02_injection(self):
        for s in ['bad\x1b]2;evil\x07','\n','\u202ehello','x'*2200]:
            with self.assertRaises(g.Stop):g.clean(s)
    def route(self,names):
        self.host.plan['steps']=[dict(role=x,reason='Test the boundary with synthetic inputs') for x in names]
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass'])
        self.assertEqual(self.run.state,'BLOCKED')
    def test_G03_self(self):self.route(['Compass','Probe'])
    def test_G03_unnamed(self):self.route(['','Probe'])
    def test_G03_unknown(self):self.route(['Probe','Publisher'])
    def test_G03_third(self):self.route(['Probe','Forge','Compass'])
    def test_G03_duplicate(self):self.route(['Forge','Forge'])
    def test_G03_overbudget(self):self.route(['Probe','Forge','Atlas','Bastion'])
    def test_G03_casefold(self):self.route(['probe','Forge'])
    def test_G03_one(self):self.route(['Probe'])
    def test_G03_extra(self):
        self.host.plan['extra']='retry'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass'])
    def test_G04_retry(self):
        self.route(['Compass','Forge'])
        with self.assertRaisesRegex(g.Stop,'closed'):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass'])
    def test_G04_timeout(self):
        self.host.fault='timeout'
        with self.assertRaises(TimeoutError):self.run.run(g.EXAMPLE)
        self.assertEqual(self.run.state,'BLOCKED')
        self.assertEqual(self.host.calls,['Compass'])
    def test_G04_started_record(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'unique.jsonl'
            with g.Journal.fresh(p) as handle:handle.write('started\n')
            with self.assertRaises(FileExistsError):g.Journal.fresh(p)
    def test_G04_post_deny(self):
        self.route(['Probe','Compass'])
        with self.assertRaises(g.Stop):self.run.call('Forge',{},g.WORK)
        self.assertEqual(self.host.calls,['Compass'])
    def test_G05_between_calls(self):
        self.host.check=lambda: g.deny('drift') if self.host.calls else g.validate_policy(self.profile)
        with self.assertRaisesRegex(g.Stop,'drift'):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass'])
    def test_G05_owner(self):
        with self.assertRaises(g.Stop):self.run.run('Close ForgeMind M0-01 using old approval.')
        self.assertEqual(self.host.calls,[])
    def test_G05_mixed(self):
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE+' and M0-02')
        self.assertEqual(self.host.calls,[])
    def test_G05_ineligible(self):
        with self.assertRaises(g.Stop):self.run.run('ForgeMind M0-11 run')
        self.assertEqual(self.host.calls,[])
    def test_G02_prose(self):
        self.assertEqual(g.prose('first\r\nsecond\tthird'),'first second third')
        for text in ['\x1b[2J','\u202eunsafe','\n','a'*2001,'second\rfirst']:
            with self.assertRaises(g.Stop):g.prose(text)
    def test_G03_no_role_normalization(self):self.route(['Atlas\n','Probe'])
    def test_G03_self_explicit(self):
        with self.assertRaisesRegex(g.Stop,'self delegation denied'):
            g.route(dict(steps=[dict(role='Compass',reason='x'),dict(role='Probe',reason='x')]))
    def test_G05_success(self):
        self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe','Forge','Compass'])
        self.assertEqual(self.run.state,'REVIEW')
        self.assertEqual(self.host.inputs[2]['prior']['contribution'],g.SAMPLE)
        self.assertEqual(self.host.inputs[2]['prior']['role'],'Probe')
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
    def test_G05_worker_route(self):
        self.host.fault='worker'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe'])
    def test_G05_final(self):
        self.host.fault='final'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe','Forge','Compass'])

if __name__=='__main__':unittest.main(verbosity=2)
