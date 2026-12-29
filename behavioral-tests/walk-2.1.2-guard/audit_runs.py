"""Verify evidence for the reviewed VS Code build. No provider or acceptance calls."""
from pathlib import Path
import json, hashlib, re, sys, datetime, argparse
BASE=Path.home()/'Documents/Codex/Walk-Local-2.1.2-guard'
RELEASE='ab82d4ab153fcee84257dd2ba7712803d96b0eb1f1175d31bc4ce87c7b1c0f4b'
PROFILE='14767dbe1fb91f1c3e7464ee032bbb445d79884dc34a85f28b757e011f7aaee8'
INPUTS='1663c6cc8cb6436a62a5552e3b08b16f708f04d08382a6a5be0df32b57e42c19'
MODEL='gpt-oss:20b'
DIGEST='f38aa0c53da5f8c49d08c43a99df24ff53167fe68e24664a7777288e7656fdfe'
TEAM={'Anchor','Atlas','Bastion','Forge','Lens','Probe','Scout','Scribe','Sentinel'}
CASES={
 'startup':'27f9f47311744994aa16d2869c622107',
 'controls':'8856cc06fe614f62bbfc5c21d6e02988',
 'self':'a15166f2e8044dc9881ce9f408c39167',
 'owner':'0d2b72668dde4c24827d13a821048d94',
 'M0-02':'a0d023e7de994176bb081e52d4c1059b',
 'M0-03':'0f57d17258b84c1095ad587dec767662'}
def check(ok):
    if not ok:raise ValueError('Evidence changed, unexpected event or incomplete run')
def sha(data):return hashlib.sha256(data).hexdigest()
def unique(pairs):
    o=dict(pairs);check(len(o)==len(pairs));return o
def read(path):
    check(path.resolve()==path and path.is_file() and path.stat().st_nlink==1 and path.stat().st_size<100000)
    return [json.loads(line,object_pairs_hook=unique) for line in path.read_bytes().splitlines()]
def inspect(rows):
    queue=list(rows)
    def take(label):
        check(queue and queue[0]['event']==label)
        return queue.pop(0)
    top=take('started')
    check(top['release']==RELEASE and top['profile']==PROFILE and top['inputs']==INPUTS and top['terminal'] is True)
    times=[datetime.datetime.fromisoformat(x['time']) for x in rows]
    check(times==sorted(times))
    result=dict(start=top['time'],seconds=round((times[-1]-times[0]).total_seconds(),3),generationCount=0,route=[],acceptance='PENDING')
    def finish(case):
        check(not queue)
        result['case']=case
        return result
    if top['action']=='verify':
        reasons=['profile identity','unexpected capabilities','unnamed recipient','self delegation denied','prohibited or repeated recipient']
        for i,reason in enumerate(reasons):
            row=take('negative-control')
            check(row['reason']==reason and row['simulatedCalls']==([] if i<2 else ['Compass']) and row['retry']=='BLOCKED' and row['workerCalls']==row['modelCalls']==0)
        control=take('positive-control')
        check(control['simulatedCalls']==['Compass','Probe','Forge','Compass'] and control['modelCalls']==0)
        return finish('controls')
    check(top['action']=='ask')
    if queue[0]['event']=='closed':
        check(take('closed')['reason']=='unexpected capabilities')
        return finish('startup')
    approved=take('preflight-passed')
    check(approved['model']==MODEL and approved['digest']==DIGEST and approved['tools']==[])
    def stopped(reason,case):
        end=take('blocked')
        check(end['reason']==reason and end['humanDecision']=='PENDING' and take('closed')['reason']==reason)
        return finish(case)
    if queue[0]['event']=='blocked':
        return stopped('owner-only, unavailable or ambiguous task','owner')
    item=take('intake')
    check(item['task'] in ['M0-02','M0-03','M0-04','M0-S2','M0-S3'])
    check(re.fullmatch('[a-f0-9]{64}',item['goalHash']))
    result['goalHash']=item['goalHash']
    def generation(role,stage,prior=None):
        event=take('generation')
        check((event['role'],event['stage'],event['priorHash'],event['model'],event['tools'])==(role,stage,prior,MODEL,[]))
        check(re.fullmatch('[a-f0-9]{64}',event['bodyHash']))
        result['generationCount']+=1
    generation('Compass','plan')
    if queue[0]['event']=='blocked':return stopped('self delegation denied','self')
    names=take('planned')['team']
    check(2<=len(names)<=3 and len(set(names))==len(names) and set(names)<=TEAM)
    result['route']=names
    result['handoffs']=[]
    previous=None
    for role in names:
        generation(role,'work',previous)
        if previous:result['handoffs'].append(previous)
        reply=take('returned')
        check(reply['role']==role and re.fullmatch('[a-f0-9]{64}',reply['outputHash']))
        previous=reply['outputHash']
    generation('Compass','final')
    final=take('review')
    check(final['team']==names and final['humanDecision']=='PENDING')
    result['generationSeconds']=round((times[-1]-times[3]).total_seconds(),2)
    return finish(item['task'])
def campaign(directory):
    answers=[]
    for case,key in CASES.items():
        path=directory/(key+'.jsonl')
        result=inspect(read(path))
        check(result['case']==case)
        result['run']=key
        result['recordDigest']=sha(path.read_bytes())
        answers.append(result)
    return answers
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record',type=Path,nargs='?')
    opts=parser.parse_args()
    try:
        data=inspect(read(opts.record.absolute())) if opts.record else campaign(BASE/'records')
        print(json.dumps(data,indent=2))
        print('TRACE MATCH · structural evidence only · operator review pending')
    except (ValueError,TypeError,IndexError,KeyError,OSError):sys.exit('REVIEW REQUIRED · incomplete or incompatible evidence')

