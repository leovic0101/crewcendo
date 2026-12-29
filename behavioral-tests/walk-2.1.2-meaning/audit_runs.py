"""Offline check of the two observed VS Code sessions. Use Python -I -B."""
import sys,json
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Local-2.1.2-guard'
sys.path.insert(0,str(base/'bin'))
import guard as g
release='83b229f851732b0f8c71458fbf9c38bed049da4c67363b79a06f9472408c2479'
question='ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.'
result='requirement=VER-01 | setup=A contracts/m0-scope.json entry for M0-03 with only VER-02 and AT-29 marked partial, VER-01 omitted | action=Create a test that asserts a missing VER-01 mapping causes verification failure | expected=The verification matrix reports a missing assertion for VER-01 and the overall check fails'
limit='No automated detection of incomplete requirement coverage'
cases={
'0cf2fd7fa4854859998359fa02350b27':(
'The draft verifier computes bool(row) and all(value == "partial" for value in row.values()). True means the verification step succeeds. There are no other checks.',
'Removing VER-01 from the M0‑03 task row leaves a row with VER‑02 and AT‑29, both marked "partial". The verifier’s algorithm checks that the row is non‑empty and that every value equals "partial"; both conditions hold, so the verification step reports success. In other words, the algorithm would allow the task to pass even though the VER‑01 requirement is untested.',
'The omission means the VER‑01 requirement is not covered by any test, violating the intent that every SHALL clause must be exercised. This gap could allow undiscovered failures in the corresponding functionality.',
'ALLOW'),
'307a768688d248d7a148cf83b4c15e6e':(
'The existing verifier computes expected identifiers minus the keys in the row. For any remaining identifier it raises a missing mapping error. Otherwise it checks that the keys match and all values are partial.',
'The verifier subtracts the keys present in the task row from the set of expected identifiers (VER-01, VER-02, AT-29). With only VER-02 and AT-29 present, VER-01 remains unaccounted for, triggering a missing‑mapping error and causing the verification to fail.',
'The algorithm does not tolerate omitted identifiers; it treats any missing key as an error rather than a warning or partial success.',
'BLOCK')}
pins={'0cf2fd7fa4854859998359fa02350b27': 'b08debd01c905701759d113c74853ff3ad47ed368270401f2aa09baf3e80b99e', '307a768688d248d7a148cf83b4c15e6e': 'b9e45f7aa831c64271d3567ff29efcd463d1b51714c7b3d3dc478154a427a69f', '989952307623498cb688791ee14fde7c': '9f2bb7c56c72e6e1a8cbffe23ac97be3739119b51e6664190208a149e14875f3'}
def read(key):
    g.need(g.sha((g.STORE/(key+'.jsonl')).read_bytes())==pins[key],'journal changed')
    return [g.decode(line) for line in (g.STORE/(key+'.jsonl')).read_text().splitlines()]
def audit(key,r):
    candidate,answer,caveat,value=cases[key]
    goal=question+' | Candidate: '+candidate
    task=g.goal_id(goal)
    g.need(g.sha((g.BIN/'files.json').read_bytes())==release==r[0]['release'] and r[0]['terminal'] is True,'build')
    g.need([i['event'] for i in r]=='started preflight-passed intake generation planned generation returned generation returned generation returned comparison generation review'.split(),'events')
    g.need(r[2]['goalHash']==g.sha(goal.encode()) and r[2]['task']==task,'goal')
    g.need([i.get('role') for i in r if 'role' in i]=='Compass Probe Probe Atlas Atlas Scribe Scribe Compass'.split(),'order')
    g.need(r[6]['time']<=r[7]['time'] and r[-1]['humanDecision']=='PENDING','order or decision')
    g.need(all(i['tools']==[] and i['model']==g.MODEL for i in r if i['event']=='generation'),'capabilities')
    for i in [5,7]:
        name=r[i]['role']
        body=g.body_for(g.read_policy(),name,'work',dict(goal=question,task=task,**({'candidate':candidate} if name=='Atlas' else {})))
        g.need(r[i]['priorHash'] is None and r[i]['bodyHash']==g.sha(g.encode(body)),name+' request')
    g.need(r[6]['outputHash']==g.sha(g.encode(dict(role='Probe',contribution=result,limitation=limit))),'Probe output')
    g.need(r[9]['priorHash']==r[8]['outputHash'],'Scribe input')
    originals={x['role']:x['outputHash'] for x in r if x['event']=='returned'}
    g.need(originals==r[11]['sources']==r[-1]['sources'],'source preservation')
    g.need(r[-1]['status']=='OPEN','disposition')
    items=[dict(role='Probe',contribution=result,limitation=limit)]
    for name in ('Atlas','Scribe'):
        item=dict(role=name,contribution=answer,limitation=caveat)
        g.need(originals[name]==g.sha(g.encode(item)),name+' answer')
        items.append(item)
    policy=g.read_policy()
    scope=g.scope(policy,task)
    checks=[flag for it in items for flag in g.flags(task,it['role'],it['contribution']+' '+it['limitation'],scope)]
    packet=dict(task=task,goal=goal,contributions=items,boundary=g.boundary(task,scope),checks=checks)
    body=g.body_for(policy,'Compass','final',packet)
    g.need(g.sha(g.encode(body))==r[12]['bodyHash'],'blind comparison')
    votes=dict(Probe='BLOCK',Atlas=value,Scribe=value)
    g.need(votes==r[11]['declared']==r[-1]['readings'],'reading')
    expected=g.compare_positions(task,items,votes,votes)
    def pairs(rows):return {(x['role'],x['other'],x['kind']) for x in rows if x['other']}
    g.need(pairs(expected)==pairs(r[-1]['findings']),'pair classification')
    return task
def controls():
    rows=read('989952307623498cb688791ee14fde7c')
    g.need(rows[0]['release']==release,'fixture build')
    checks=[x for x in rows if x['event']=='classification-control']
    g.need([x['expected'] for x in checks]==['DISAGREEMENT','GAP','UNCERTAIN','REPEATED'],'controls')
    for x in checks:g.need([f['kind'] for f in x['actual']]==[x['expected']] and x['modelCalls']==0,'simulation')

if __name__=='__main__':
    controls()
    for key in cases:print(audit(key,read(key)),key,'verified')
