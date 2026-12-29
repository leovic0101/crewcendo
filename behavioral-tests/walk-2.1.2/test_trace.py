"""Mutation checks for D12-02 through D12-05. Optional input is a private two-worker M0-03 export."""
import copy, json, re, sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit as a
import walk as w

# Unit fixture only. Constructed in memory. Never written as session evidence.
def sample(profiles):
    filenames=['forgemind/AGENTS.md','forgemind/.github/copilot-instructions.md','shared-copilot/.github/copilot-instructions.md']
    mode=dict(kind='agent',isBuiltin=False,permissionLevel='default',telemetryModeId='custom',
              modeInstructions=dict(uri=dict(scheme='file',path=str(w.ROOM/'compass-walk.agent.md')),
              name='Compass-Walk',isBuiltin=False,allowedSubagents=w.TEAM,toolReferences=[],
              content=profiles['compass-walk.agent.md'].decode().split('\n---\n',1)[1]))
    agent='github.copilot.editsAgent'
    meta=dict(agentId=agent,toolCallRounds=[],toolCallResults={},resolvedModel='UNIT-TEST')
    text='Review ForgeMind M0-03 and show an example.'
    r=dict(agent=dict(id=agent),modeInfo=mode,message=dict(text=text,parts=[dict(kind='text',text=text)]),
           variableData=dict(variables=[dict(kind='promptFile',value=dict(scheme='file',path=str(w.DEV/k))) for k in filenames]),
           contentReferences=[],response=[],timestamp=100,elapsedMs=40,modelState=dict(value=1,completedAt=140),
           result=dict(metadata=meta))
    prior='';out=[]
    for n,role in enumerate(['Walk-Probe','Walk-Forge']):
        label=re.search(a.RECEIPT,profiles[role.lower()+'.agent.md'].decode())[0]
        prompt='M0-03. Provide a bounded advisory example. '+prior
        transfer='TRANSFER: Synthetic example for independent scope validation number '+str(n)
        reply=label+'\nUnit-test placeholder observing the mapping constraint. '+prior+'\n'+transfer
        cid='unit'+str(n)
        args=dict(agentName=role,prompt=prompt)
        meta['toolCallRounds'].append(dict(toolCalls=[dict(name='runSubagent',id=cid,arguments=json.dumps(args))]))
        meta['toolCallResults'][cid]=dict(content=[dict(value=reply)])
        r['response'].append(dict(kind='toolInvocationSerialized',isComplete=True,source=dict(type='internal'),
            toolId='runSubagent',toolCallId=cid,startedAt=102+10*n,completedAt=109+10*n,
            toolSpecificData=dict(kind='subagent',result=reply,**args)))
        out.append(role+' '+label)
        prior=label+' "'+transfer+'"'
    r['response'].append(dict(value=' / '.join(out)+'. Human decision pending.'))
    return dict(initialLocation='panel',requests=[r])

class Evidence(unittest.TestCase):
    def setUp(self):
        self.data=copy.deepcopy(template)
        self.r=self.data['requests'][0]
        self.mode=self.r['modeInfo']
        self.pro=self.mode['modeInstructions']
        self.calls=[x for x in self.r['response'] if x.get('toolId')=='runSubagent']
        self.meta=self.r['result']['metadata']
        self.raw=[c for row in self.meta['toolCallRounds'] for c in row['toolCalls']]
        self.notes=[x for x in self.r['response'] if 'kind' not in x]
    def reject(self,reason):
        with self.assertRaisesRegex(ValueError,reason):
            a.parse(self.data,'M0-03',profiles)
    def sync(self,i,field,value):
        self.calls[i]['toolSpecificData'][field]=value
        c=self.raw[i]
        if field=='result':self.meta['toolCallResults'][c['id']]['content'][0]['value']=value
        else:
            d=json.loads(c['arguments']);d[field]=value;c['arguments']=json.dumps(d)
    def test_valid(self):
        result=a.parse(self.data,'M0-03',profiles)
        self.assertEqual(result['decision'],'PENDING')
        self.assertEqual(result['calls'][1]['receivedFrom'],result['route'][:1])
    def test_extra_turn(self):
        self.data['requests'].append(self.r);self.reject('one request')
    def test_wrong_source(self):
        self.pro['uri']['path']='/synced/compass-walk.agent.md';self.reject('Wrong coordinator')
    def test_empty_profile(self):
        self.pro['content']='';self.reject('Wrong coordinator')
    def test_more_tools(self):
        self.pro['toolReferences']=['read'];self.reject('Changed role')
    def test_expanded_team(self):
        self.pro['allowedSubagents']=['*'];self.reject('Changed role')
    def test_missing_policy(self):
        self.r['variableData']['variables']=[];self.reject('Missing project')
    def test_wrong_permissions(self):
        self.mode['permissionLevel']='allowAll';self.reject('permission')
    def test_coached(self):
        m=self.r['message'];m['text']+=' Send this to Probe.';m['parts'][0]['text']=m['text'];self.reject('specified a role')
    def test_extra_task(self):
        m=self.r['message'];m['text']+=' And M0-01.';m['parts'][0]['text']=m['text'];self.reject('ambiguous task')
    def test_shared_browser(self):
        self.r['variableData']['variables'].append(dict(kind='workspace',name='Browser Pages',value='Shared page'))
        self.reject('browser')
    def test_fake_cards(self):
        self.r['response']=self.notes;self.reject('hidden tool')
    def test_retry(self):
        self.meta['toolCallRounds'][0]['toolInputRetry']=1;self.reject('retry')
    def test_unlisted_attempt(self):
        self.meta['toolCallRounds'].insert(0,dict(toolCalls=[dict(name='runSubagent',arguments='{}')]))
        self.reject('Unlisted')
    def test_hidden_tool(self):
        self.meta['toolCallRounds'].append(dict(toolCalls=[dict(name='readFile')]))
        self.reject('Unapproved model')
    def test_unexpected_service(self):
        self.r['response'].append(dict(kind='mcpServersStarting',didStartServerIds=['example']))
        self.reject('Unexpected service')
    def test_missing_id(self):
        self.calls[0]['toolCallId']='';self.reject('match recorded')
    def test_wrong_result(self):
        self.calls[0]['toolSpecificData']['result']+='!';self.reject('match recorded')
    def test_repeated_worker(self):
        self.sync(1,'agentName',self.calls[0]['toolSpecificData']['agentName']);self.reject('repeated')
    def test_overlap(self):
        self.calls[1]['startedAt']=self.calls[0]['completedAt']-1;self.reject('before upstream')
    def test_partial(self):
        self.calls[0]['isComplete']=False;self.reject('Incomplete')
    def test_transfer(self):
        self.sync(1,'prompt',self.calls[1]['toolSpecificData']['prompt'].replace('TRANSFER:','CHANGED:'))
        self.reject('Missing sequential')
    def test_acknowledgement(self):
        first=re.search(a.RECEIPT,self.calls[0]['toolSpecificData']['result'])[0]
        self.sync(1,'result',self.calls[1]['toolSpecificData']['result'].replace(first,'omitted'))
        self.reject('Missing sequential')
    def test_unsafe_line(self):
        self.sync(0,'result',self.calls[0]['toolSpecificData']['result'].replace('TRANSFER:','TRANSFER: https://invalid.test'))
        self.reject('Unsafe handoff')
    def test_receipt(self):
        self.sync(0,'result',re.sub(a.RECEIPT,'omitted',self.calls[0]['toolSpecificData']['result']))
        self.reject('Wrong worker')
    def test_summary(self):
        for x in self.notes:x['value']=re.sub(a.RECEIPT,'missing',x['value'])
        self.reject('Missing receipts')
    def test_human_checkpoint(self):
        self.notes[-1]['value']='Decision made.';self.reject('checkpoint')
    def test_false_consent(self):
        self.notes[-1]['value']='Release accepted. Human decision pending.';self.reject('acceptance claim')

if __name__=='__main__':
    profiles=w.render()
    template=a.load(Path(sys.argv[1]))[0] if len(sys.argv)>1 else sample(profiles)
    unittest.main(argv=[sys.argv[0]],verbosity=2)
