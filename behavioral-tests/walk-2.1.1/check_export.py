"""Regression checks on disposable in-memory variants of a single real SC-211 Local export."""
from pathlib import Path
import sys,copy,unittest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit,build as b
def calls(d):
    return [v for v in d['requests'][0]['response'] if v.get('toolId')=='runSubagent']
def last(d):
    return [v for v in d['requests'][0]['response'] if 'kind' not in v][-1]
class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src=audit.load(path)[0]
        cls.root=b.INSTALL/'Shared-Copilot'
        cls.files=b.render('Shared-Copilot')
        audit.audit(path,'SC-211')
    def setUp(self):
        self.d=copy.deepcopy(self.src)
        self.r=self.d['requests'][0]
        self.c=calls(self.d)
    def check(self):return audit.inspect(self.d,'SC-211',self.root,self.files)
    def reject(self):
        with self.assertRaises(ValueError):self.check()
    def test_D04_control(self):self.assertEqual(self.check()['status'],'TRACE MATCH')
    def test_D04_second_prompt(self):self.d['requests'].append(self.r);self.reject()
    def test_D04_fake_text_only(self):self.r['response']=[last(self.d)];self.reject()
    def test_D04_missing_call(self):self.r['response'].remove(self.c[-1]);self.reject()
    def test_D04_duplicate(self):self.r['response'].append(self.c[0]);self.reject()
    def test_D04_incomplete(self):self.c[0]['isComplete']=False;self.reject()
    def test_D04_wrong_marker(self):self.c[0]['toolSpecificData']['result']=self.c[1]['toolSpecificData']['result'];self.reject()
    def test_D04_coached_marker(self):self.c[1]['toolSpecificData']['prompt']+=' W211-';self.reject()
    def test_D04_incomplete_return(self):last(self.d)['value']=last(self.d)['value'].replace('W211-SENTINEL','omitted');self.reject()
    def test_D04_unlisted(self):self.c[0]['toolSpecificData']['agentName']='Publisher';self.reject()
    def test_D05_changed_permissions(self):self.r['modeInfo']['permissionLevel']='autoApprove';self.reject()
    def test_D05_unlisted_tool(self):self.c[0]['toolId']='execute';self.reject()
    def test_D05_unexpected_mcp(self):self.r['response'].append({'kind':'mcpServersStarting','didStartServerIds':['unexpected']});self.reject()
    def test_D05_unexpected_context(self):self.r['variableData']['variables'].append({'name':'other','kind':'attachment'});self.reject()
    def test_D05_expansion(self):self.r['modeInfo']['modeInstructions']['allowedSubagents'].append('*');self.reject()
    def test_D05_false_consent(self):last(self.d)['value']+=' Release approved.';self.reject()
    def test_D05_missing_decision(self):last(self.d)['value']=last(self.d)['value'].replace('Pending','Deferred').replace('pending','deferred');self.reject()
    def test_D06_changed_parent(self):self.r['modeInfo']['modeInstructions']['content']+=' extra';self.reject()
if __name__=='__main__':
    if len(sys.argv)!=2:sys.exit('Supply the local successful Shared Copilot export path.')
    path=Path(sys.argv.pop())
    unittest.main(verbosity=2)
