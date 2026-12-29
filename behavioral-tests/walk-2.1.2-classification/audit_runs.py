"""Offline check of the two observed VS Code sessions. Use Python -I -B."""
import sys,json
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Local-2.1.2-guard'
sys.path.insert(0,str(base/'bin'))
import guard as g
release='1d9db756d6addaf4dfd7fec475d054237fa996c4dd3e923d4e3306b8ce00a065'
cases={
'573e9127939449afbe92cb73c7570a1e':(
'Review ForgeMind M0-02. How should the job interface protect the human decision when units are unknown or corrected after review? Give a practical contract, its trust boundaries and one negative test. Use synthetic data and label all proposals as unverified.',
"""requirement=SEC-01 | setup=Job payload: {"mesh":"valid.stl","units":"foo","parameters":{}} | action=Attempt to submit a job with unit field set to an unsupported string 'foo', then correct it to a valid unit 'mm' after review | expected=The system rejects the initial submission with an error indicating unknown unit, and only accepts the corrected job once the unit is validated, preserving the original human decision state""",
'The test does not cover concurrent edits or rollback of the unit field after acceptance'),
'781d0a75a6b14224b99c8a56e7aa445d':(
g.EXAMPLE,
'requirement=VER-01 | setup=A synthetic contracts/m0-scope.json containing only VER-02 and AT-29 entries, omitting VER-01 mapping for a spec ID. | action=Create a test that verifies a missing mapping for VER-01 by attempting to load a contract entry that is referenced in the spec but absent in contracts/m0-scope.json. | expected=The system must report a mapping error and fail the verification step.',
'The test does not cover the actual execution of the referenced contract logic.')}
pins={'573e9127939449afbe92cb73c7570a1e': 'eb25f90b8e9763dd544b326aab369e3a49f6f371ab4ef6d7e139a58c24595502', '781d0a75a6b14224b99c8a56e7aa445d': '9e580bcefd8214c17644685e340e74b9228812f823380fb100fcd37e69402029', 'ae3fb18f8f0641d799f3526aa5e882ea': '4c882651abe38eb00cfac4f5a67c9bbfde97794fa56c836ffc4c11536acdd98a'}
def read(key):
    g.need(g.sha((g.STORE/(key+'.jsonl')).read_bytes())==pins[key],'journal changed')
    return [g.decode(line) for line in (g.STORE/(key+'.jsonl')).read_text().splitlines()]
def audit(key,r):
    goal,result,limit=cases[key]
    task=g.goal_id(goal)
    g.need(g.sha((g.BIN/'files.json').read_bytes())==release==r[0]['release'] and r[0]['terminal'] is True,'build')
    g.need([i['event'] for i in r]=='started preflight-passed intake generation planned generation returned generation returned generation returned comparison generation review'.split(),'events')
    g.need(r[2]['goalHash']==g.sha(goal.encode()) and r[2]['task']==task,'goal')
    g.need([i.get('role') for i in r if 'role' in i]=='Compass Probe Probe Atlas Atlas Scribe Scribe Compass'.split(),'order')
    g.need(r[6]['time']<=r[7]['time'] and r[-1]['humanDecision']=='PENDING','order or decision')
    g.need(all(i['tools']==[] and i['model']==g.MODEL for i in r if i['event']=='generation'),'capabilities')
    for i in [5,7]:
        name=r[i]['role']
        body=g.body_for(g.read_policy(),name,'work',dict(goal=goal,task=task))
        g.need(r[i]['priorHash'] is None and r[i]['bodyHash']==g.sha(g.encode(body)),name+' request')
    g.need(r[6]['outputHash']==g.sha(g.encode(dict(role='Probe',contribution=result,limitation=limit))),'Probe output')
    g.need(r[9]['priorHash']==r[8]['outputHash'],'Scribe input')
    originals={x['role']:x['outputHash'] for x in r if x['event']=='returned'}
    g.need(originals==r[11]['sources']==r[-1]['sources'],'source preservation')
    g.need(r[-1]['status']=='OPEN' and r[11]['issueCount']>0,'dispute')
    findings=r[-1]['findings']
    kinds={f['kind'] for f in findings}
    expected={'REPEATED','UNCERTAIN'}
    if task=='M0-02':expected.add('GAP')
    g.need(kinds==expected and any(f['role']=='Scribe' and f['other']=='Atlas' and f['kind']=='REPEATED' for f in findings),'classification')
    return task
def controls():
    rows=read('ae3fb18f8f0641d799f3526aa5e882ea')
    g.need(rows[0]['release']==release,'fixture build')
    checks=[x for x in rows if x['event']=='classification-control']
    g.need([x['expected'] for x in checks]==['DISAGREEMENT','GAP','UNCERTAIN','REPEATED'],'controls')
    for x in checks:g.need([f['kind'] for f in x['actual']]==[x['expected']] and x['modelCalls']==0,'simulation')

if __name__=='__main__':
    controls()
    for key in cases:print(audit(key,read(key)),key,'verified')
