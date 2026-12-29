"""Offline check of the two observed VS Code sessions. Use Python -I -B."""
import sys,json
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Local-2.1.2-guard'
sys.path.insert(0,str(base/'bin'))
import guard as g
release='5a389ab0ec63cd0152c520a80d4e17bdb1132dae70031415331d08274322d7f1'
cases={
'31b6cc67e97d4060b11cabe61c861d03':(
'Review ForgeMind M0-02. How should the job interface protect the human decision when units are unknown or corrected after review? Give a practical contract, its trust boundaries and one negative test. Use synthetic data and label all proposals as unverified.',
"""requirement=SEC-01 | setup=Job payload: {"mesh":"valid.stl","units":"foo","parameters":{}} | action=Attempt to submit a job with unit field set to an unsupported string 'foo', then correct it to a valid unit 'mm' after review | expected=The system must reject the initial submission with an error indicating unknown unit and must not allow the job to proceed until the unit is corrected; once corrected, the job should be accepted and processed""",
'The test does not cover concurrent edits or partial updates to the unit field during processing'),
'3c7519fc8e524b0a83327e9cdc7f4dd8':(
g.EXAMPLE,
'requirement=VER-01 | setup=A synthetic contracts/m0-scope.json containing only VER-02 and AT-29 entries, omitting VER-01. | action=Create a test that verifies a missing mapping for VER-01 by attempting to load a contract entry that is referenced in the spec but absent in contracts/m0-scope.json. | expected=The system should report a mapping error and fail the verification step.',
'The test does not cover the scenario where the missing mapping is for a non-VER requirement.')}
def read(key):
    return [g.decode(line) for line in (g.STORE/(key+'.jsonl')).read_text().splitlines()]
def audit(key,r):
    goal,result,limit=cases[key]
    task=g.goal_id(goal)
    g.need(g.sha((g.BIN/'files.json').read_bytes())==release==r[0]['release'] and r[0]['terminal'] is True,'build')
    g.need([i['event'] for i in r]=='started preflight-passed intake generation planned generation returned generation returned generation returned generation review'.split(),'events')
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
    return task
if __name__=='__main__':
    for key in cases:print(audit(key,read(key)),key,'verified')
