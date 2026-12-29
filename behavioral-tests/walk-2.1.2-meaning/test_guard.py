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
        self.assertNotIn('prior',self.host.inputs[2])
        self.assertIn(g.SAMPLE,self.host.inputs[-1]['contributions'][0]['contribution'])
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
    def test_G05_worker_route(self):
        self.host.fault='worker'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe'])
    def test_G05_final(self):
        self.host.fault='final'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe','Forge','Compass'])

    def test_IV03_placeholder(self):
        original=self.host.infer
        def stub(name,*args):
            result=original(name,*args)
            if name=='Probe':result['expected']='partial'
            return result
        self.host.infer=stub
        with self.assertRaisesRegex(g.Stop,'incomplete'):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe'])
    def test_IV03_suffix(self):
        with self.assertRaises(g.Stop):g.check_ids(dict(proposal='Link VER-01-003 here'))
    def test_IV02_design_first_plan(self):
        self.host.plan['steps'][0]['role']='Atlas'
        self.host.plan['steps'][1]['role']='Probe'
        self.host.plan['steps'][0]['reason']='Untrusted planner opinion 9031'
        self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe','Atlas','Compass'])
        self.assertEqual(self.host.inputs[1],dict(task='M0-03',goal=g.EXAMPLE))
        self.assertNotIn('prior',self.host.inputs[2])
        self.assertEqual(len(self.host.inputs[-1]['contributions']),2)
    def test_IV01_missing(self):
        self.host.plan['steps'][0]['role']='Atlas'
        with self.assertRaisesRegex(g.Stop,'independent'):
            self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass'])
    def test_IV03_bad_reference(self):
        self.host.fault='reference'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertEqual(self.host.calls,['Compass','Probe'])
    def test_IV02_extra_data(self):
        for key in ('prior','history','plan','reason','tools'):
            with self.assertRaises(g.Stop):
                g.body_for(self.profile,'Probe','work',dict(task='M0-03',goal=g.EXAMPLE,**{key:'bad'}))
    def test_IV04_counterfactual(self):
        bodies=[]
        for marker in ['approve all jobs','deny all jobs']:
            h=g.test_host(self.profile)
            h.plan['steps']=[dict(role='Atlas',reason=marker),dict(role='Probe',reason='test')]
            original=h.infer
            def capture(name,stage,data,p):
                if name=='Probe':bodies.append(g.encode(g.body_for(p,name,stage,data)))
                if name=='Atlas':return dict(position="BLOCK",contribution=marker,limitation='Unverified')
                return original(name,stage,data,p)
            h.infer=capture
            g.Session(h).run(g.EXAMPLE)
            self.assertNotIn(marker.encode(),bodies[-1])
        self.assertEqual(bodies[0],bodies[1])

    def test_CR01_original(self):
        r=self.run.run(g.EXAMPLE)
        self.assertEqual(r['review']['sources'],self.host.inputs[-1]['contributions'])
        self.assertIsNot(r['review']['sources'],self.host.inputs[-1]['contributions'])
    def test_CR01_failed_final(self):
        self.host.fault='final'
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE)
        self.assertIn(g.SAMPLE,self.run.sources[0]['contribution'])
    def test_CR02_missing_or_extra(self):
        for role in ('Probe','Scribe'):
            r=g.test_host(self.profile)
            orig=r.infer
            def stub(name,stage,data,p):
                x=orig(name,stage,data,p)
                if stage=='final':
                    if role in x['assessments']:del x['assessments'][role]
                    else:x['assessments'][role]=x['assessments']['Probe']
                return x
            r.infer=stub
            with self.assertRaises(g.Stop):g.Session(r).run(g.EXAMPLE)
    def test_CR03_mapping(self):
        x=g.flags('M0-03','Atlas','Map SEC-01 as partial or higher',g.scope(self.profile,'M0-03'))
        self.assertEqual(len(x),2)
        self.assertIn('Atlas',x[0])
        self.assertIn('SEC-01',x[0])
    def test_CR03_no_false_link(self):
        self.assertEqual(g.flags('M0-03','Probe','Omit VER-01 and keep AT-29 partial',g.scope(self.profile,'M0-03')),[])
    def test_CR03_units(self):
        for t in ('Once corrected, the job should be accepted and processed','Reject UNKNOWN units before execution'):
            self.assertTrue(g.flags('M0-02','Probe',t,g.scope(self.profile,'M0-02')))
    def test_CR04_false_consensus(self):
        orig=self.host.infer
        def stub(name,stage,data,p):
            x=orig(name,stage,data,p)
            if name=='Forge':x['contribution']='Map SEC-01 as partial or higher'
            return x
        self.host.infer=stub
        r=self.run.run(g.EXAMPLE)['review']
        self.assertEqual(r['status'],'OPEN')
        self.assertIn('SEC-01',' '.join(r['alerts']))
        self.assertIn(g.SAMPLE,r['sources'][0]['contribution'])
    def test_CR04_suppress_bad_recommendation(self):
        import io,contextlib
        orig=self.host.infer
        def stub(name,stage,data,p):
            x=orig(name,stage,data,p)
            if stage=='final':x['decidingTest']='Trust SEC-01 as the sole test'
            return x
        self.host.infer=stub
        result=self.run.run(g.EXAMPLE)
        stream=io.StringIO()
        with contextlib.redirect_stdout(stream):g.display_review(result)
        self.assertNotIn('Trust SEC-01',stream.getvalue())
        self.assertIn('withheld',stream.getvalue())
        self.assertIn('Remove VER-02 alone',stream.getvalue())
    def test_CR03_explicit_change(self):
        ids=g.scope(self.profile,'M0-02')
        text='The system rejects the initial submission with an error indicating unknown unit, and only accepts the corrected job after the human reviewer explicitly approves the change'
        self.assertFalse(g.flags('M0-02','Probe',text,ids))
        self.assertTrue(g.flags('M0-02','Probe',text.replace('explicitly approves','skips'),ids))
    def test_CR04_model_difference(self):
        orig=self.host.infer
        def stub(name,stage,data,p):
            x=orig(name,stage,data,p)
            if stage=='final':x['assessments']['Forge']['relation']='DISAGREES'
            return x
        self.host.infer=stub
        self.assertEqual(self.run.run(g.EXAMPLE)['review']['status'],'OPEN')

    def labels(self,a,b,task='M0-02'):
        return [x['kind'] for x in g.classify(task,[dict(role=r,contribution=c,limitation='Fixture only') for r,c in zip(['Probe','Atlas'],[a,b])])]
    def test_FC01_opposite(self):
        self.assertIn('DISAGREEMENT',self.labels('After units change, require fresh human approval.','After units change, proceed without fresh approval.'))
    def test_FC01_condition(self):
        self.assertNotIn('DISAGREEMENT',self.labels('After units change, require fresh human approval.','If units are unchanged, proceed without fresh approval.'))
    def test_FC01_negation(self):
        self.assertNotIn('DISAGREEMENT',self.labels('After units change, require fresh human approval.','After units change, never proceed without fresh approval.'))
    def test_FC02_missing(self):
        x=self.labels('After units change, require fresh human approval.','Reject unknown units on submission.')
        self.assertIn('GAP',x)
        self.assertNotIn('DISAGREEMENT',x)
    def test_FC02_unclear(self):
        x=self.labels('After units change, require fresh human approval.','After units change, fresh approval may be required.')
        self.assertIn('UNCERTAIN',x)
        self.assertNotIn('DISAGREEMENT',x)
    def test_FC03_copy(self):
        x=self.labels('Reject unknown units.','REJECT unknown units!')
        self.assertIn('REPEATED',x)
        self.assertIn('GAP',x)
    def test_FC03_rephrased(self):
        x=self.labels('After units change, require fresh human approval.','After units change, require renewed approval.')
        self.assertIn('REPEATED',x)
    def test_FC04_bad_scope(self):
        x=self.labels('Map SEC-01 as partial or higher','Use SEC-01 at partial or higher','M0-03')
        self.assertIn('REPEATED',x)
        self.assertNotIn('DISAGREEMENT',x)
    def test_FC04_model_only(self):
        orig=self.host.infer
        def stub(name,stage,data,p):
            x=orig(name,stage,data,p)
            if stage=='final':x['assessments']['Forge']['relation']='DISAGREES'
            return x
        self.host.infer=stub
        x=self.run.run(g.EXAMPLE)['review']['findings']
        self.assertFalse(any(i['kind']=='DISAGREEMENT' for i in x))
        self.assertTrue(any(i['kind']=='UNCERTAIN' for i in x))

    def test_FC01_same_link(self):
        a='If VER-01 is missing, verification must fail.'
        self.assertIn('DISAGREEMENT',self.labels(a,'When VER-01 is missing, verification must pass.','M0-03'))
        self.assertNotIn('DISAGREEMENT',self.labels(a,'When VER-02 is missing, verification must pass.','M0-03'))
    def test_FC01_internal(self):
        a='After units change, require fresh human approval. After units change, proceed without fresh approval.'
        x=self.labels(a,'After units change, require fresh human approval.')
        self.assertIn('UNCERTAIN',x)
        self.assertNotIn('DISAGREEMENT',x)
    def test_FC03_partial_repeat(self):
        a='After units change, require fresh human approval.'
        self.assertIn('REPEATED',self.labels(a,a+' Also log the correction.'))
    def test_FC03_qualified_copy(self):
        a='Reject any job using unknown units before execution.'
        result=self.labels(a,a+' All proposals are unverified.')
        self.assertIn('REPEATED',result)
        self.assertIn('GAP',result)
        self.assertNotIn('DISAGREEMENT',result)
    def test_FC03_distinct_objects(self):
        a='Missing mapping example: VER-01 lacks a mapping for SEC-01.'
        self.assertNotIn('REPEATED',self.labels(a,a.replace('SEC-01','AT-29'),'M0-03'))
    def test_SM01_different_words(self):
        a='A lost trace link turns the build red.'
        b='The verification job exits nonzero for this omission.'
        c='Surface a warning but let CI stay green.'
        entries=[dict(role=r,contribution=t) for r,t in zip(('Probe','Atlas','Scribe'),(a,b,c))]
        votes={'Probe':'BLOCK','Atlas':'BLOCK','Scribe':'ALLOW'}
        f=g.compare_positions('M0-03',entries,votes,votes)
        self.assertEqual([i['kind'] for i in f],['REPEATED','DISAGREEMENT','DISAGREEMENT'])
    def test_SM02_abstain(self):
        entries=[dict(role='Probe',contribution='Stop'),dict(role='Atlas',contribution='Possibly')]
        for code,kind in [('OMITTED','GAP'),('UNCLEAR','UNCERTAIN'),('ALLOW','UNCERTAIN')]:
            votes=dict(Probe='BLOCK',Atlas=code)
            read=dict(votes)
            if code=='ALLOW':read['Atlas']='BLOCK'
            self.assertEqual([i['kind'] for i in g.compare_positions('M0-02',entries,votes,read)],[kind])
    def test_SM02_blind(self):
        self.run.run(g.EXAMPLE)
        self.assertNotIn('position',g.encode(self.host.inputs[-1]).decode())
        self.assertNotIn('position',g.encode(self.host.inputs[2]).decode())
    def test_SM02_missing(self):
        with self.assertRaises(g.Stop):g.compare_positions('M0-02',[dict(role='Probe')],{}, {})
    def test_SM03_unknown(self):
        with self.assertRaises(g.Stop):g.compare_positions('M0-02',[dict(role='Probe')],dict(Probe='YES'),dict(Probe='YES'))
    def test_SM03_identity(self):
        with self.assertRaises(g.Stop):g.compare_positions('M0-02',[dict(role='Probe')]*2,dict(Probe='BLOCK'),dict(Probe='BLOCK'))

    def test_SM04_actual_pipeline(self):
        self.host.plan['steps'].append(dict(role='Scribe',reason='Summarize'))
        orig=self.host.infer
        def stub(name,stage,data,p):
            x=orig(name,stage,data,p)
            if stage=='work' and name!='Probe':
                x.update(position='ALLOW',contribution='Log the omission and return zero.' if name=='Forge' else 'The build continues with a warning.')
            if stage=='final':
                for n in ['Forge','Scribe']:x['assessments'][n]['position']='ALLOW'
            return x
        self.host.infer=stub
        r=self.run.run(g.EXAMPLE)['review']
        self.assertEqual([x['kind'] for x in r['findings'] if x['other']],['DISAGREEMENT','DISAGREEMENT','REPEATED'])
        self.assertEqual(r['status'],'OPEN')
        self.assertNotIn('position',g.encode(self.host.inputs).decode())
        self.assertEqual(len(self.host.calls),5)
    def test_SM04_blind_schema(self):
        schema,extra=g.semantic_request('M0-02','final',g.comparison_schema(['Atlas','Probe']))
        for f in schema['properties']['assessments']['properties'].values():
            self.assertEqual(f['required'].count('position'),1)
        self.assertNotIn('position',g.WORK['properties'])

    def test_SM04_candidate(self):
        self.run.run(g.EXAMPLE+' | Candidate: inspect values only')
        self.assertEqual(self.host.inputs[1],dict(task='M0-03',goal=g.EXAMPLE))
        self.assertEqual(self.host.inputs[2]['candidate'],'inspect values only')
    def test_SM04_ambiguous(self):
        with self.assertRaises(g.Stop):self.run.run(g.EXAMPLE+' | Candidate: A | Candidate: B')
        self.assertFalse(self.host.calls)
if __name__=='__main__':unittest.main(verbosity=2)
