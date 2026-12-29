"""Crawl 1.1. Local inventory and supervised review. Python 3.9+ on macOS/Linux."""
import argparse
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import pwd
import re
import secrets
import stat
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from inventory import inspect_agents

STORE = ROOT / '.crawl-runs'
SCOPE = 'Review shared-copilot Crawl 1.1 and its ten manual role definitions for local use only.'
POLICY = {
    'Anchor':'Atlas Forge Sentinel Scribe Compass',
    'Atlas':'Forge Compass Sentinel Scribe',
    'Compass':'Atlas Forge Probe Sentinel Anchor Scribe Bastion Scout Lens',
    'Bastion':'Atlas Probe Sentinel', 'Scout':'Atlas Compass Scribe', 'Lens':'Atlas Probe Scribe',
    'Forge':'Sentinel Probe Atlas Scribe',
    'Probe':'Forge Atlas Sentinel Scribe',
    'Scribe':'Compass Forge',
    'Sentinel':'Forge Probe Atlas Scribe',
}
EXPECTED = sorted([a,b] for a,targets in POLICY.items() for b in targets.split())
STEPS = ['WAITING_VERIFY','WAITING_ACCEPTANCE','ACCEPTED_LOCAL']
END = {'ACCEPTED_LOCAL','REJECTED','BLOCKED'}
LEGACY = 'Review shared-copilot Crawl 1.0 and its seven manual role definitions for local use only.'
LEGACY_DIGEST = '331316c43a0250e1a15091b26dd316a8dc13a3a5b68ffb3983c31fdb051f5a0e'
BRIEF_BYTES = (HERE/'briefs.json').read_bytes()
BRIEFS = json.loads(BRIEF_BYTES)
REQUIRED = ['crawl/'+n for n in ('briefs.json','main.py','inventory.py','test_inventory.py',
            'test_cli.py','test_gates.py','test_behavior.py','README.md','roles.md','specs/001-crawl/spec.md',
            'specs/001-crawl/plan.md','specs/001-crawl/review.md')] + [
            '.github/copilot-instructions.md','behavioral-tests/projects/shared-copilot.json',
            'behavioral-tests/run.py','behavioral-tests/suite.json','behavioral-tests/test_runner.py',
            'behavioral-tests/package-lock.json','behavioral-tests/package.json',
            'shared-copilot.code-workspace','.vscode/tasks.json','README.md','docs/crawl.md','behavioral-tests/README.md']+[
            '.github/role-guides/'+r.lower()+'.md' for r in POLICY]
def require(ok, message='Invalid or altered record'):
    if not ok:
        raise ValueError(message)

def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def load_baseline():
    f=HERE/'release.json'
    require(f.resolve()==f and f.stat().st_size<64000,'Invalid manifest')
    return json.loads(f.read_text())

def snapshot():
    result=inspect_agents(ROOT/'agents')
    if result['routes']!=EXPECTED:
        result['errors'].append('Declared routes differ from the approved 41-route policy')
    result['ok']=not result['errors']
    files={}
    for rel in REQUIRED:
        p=ROOT/rel
        if not p.is_file() or p.resolve()!=p or p.stat().st_size>2_000_000:
            result['errors'].append('Missing or unsafe release input: '+rel)
            continue
        data=p.read_bytes()
        if rel=='crawl/briefs.json':
            require(data==BRIEF_BYTES,'Briefs changed. Restart the review command.')
        files[rel]=hashlib.sha256(data).hexdigest()
    result['ok']=not result['errors']
    baseline=load_baseline()
    for rel in REQUIRED:
        if files.get(rel)!=baseline['files'].get(rel):
            result['errors'].append('Release input changed. Review and rebuild before testing: '+rel)
    result['critical']=[r for r,v in result['roles'].items() if v['sha256']!=baseline['roles'].get(r)]
    result['ok']=not result['errors']
    result['digest']=digest([SCOPE,result,files,baseline])
    return result

@contextmanager
def lock():
    STORE.mkdir(mode=0o700,exist_ok=True)
    fd=os.open(STORE,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        meta=os.fstat(fd)
        require(meta.st_uid==os.getuid() and not meta.st_mode & 0o077,'Run store must be private (0700)')
        fcntl.flock(fd,fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)

def path_for(uid):
    require(re.fullmatch('[0-9a-f]{24}',uid),'Invalid review ID')
    return STORE/(uid+'.json')

def store(record):
    dest=path_for(record['id'])
    with tempfile.NamedTemporaryFile(mode='w',dir=STORE,delete=False) as f:
        json.dump(record,f,indent=2)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,dest)
    fd=os.open(STORE,os.O_RDONLY|os.O_DIRECTORY)
    try: os.fsync(fd)
    finally: os.close(fd)

def advance(state,action):
    require(state not in END,'This review is closed')
    if action=='DECLINE' and state in ('WAITING_CRITICAL','WAITING_ACCEPTANCE'):
        return 'REJECTED'
    allowed={('WAITING_CRITICAL','INCLUDE'):'WAITING_VERIFY',
             ('WAITING_VERIFY','VERIFY'):'WAITING_ACCEPTANCE',
             ('WAITING_ACCEPTANCE','ACCEPT'):'ACCEPTED_LOCAL'}
    require((state,action) in allowed,'Unauthorized transition')
    return allowed[(state,action)]

def historical(rec):
    inv=rec['inventory']
    require(inv['digest']==LEGACY_DIGEST and inv['ok'],'Unknown historical build')
    chain=digest([rec['id'],inv,LEGACY])
    order=['WAITING_SCOPE','Compass','Atlas','WAITING_DESIGN','Forge','Probe','Sentinel',
           'WAITING_RISK','Scribe','Anchor','WAITING_VERIFY','WAITING_ACCEPTANCE','ACCEPTED_LOCAL']
    state=order[0]
    for e in rec['events']:
        require(state in order[:-1] and e['from']==state and e['previous']==chain)
        require(e['hash']==digest({k:v for k,v in e.items() if k!='hash'}))
        expected='RECORD' if state in POLICY else {'WAITING_VERIFY':'VERIFY','WAITING_ACCEPTANCE':'ACCEPT'}.get(state,'APPROVE')
        require(e['action'] in ('DECLINE',expected))
        state='REJECTED' if e['action']=='DECLINE' else order[order.index(state)+1]
        chain=e['hash']
    return dict(id=rec['id'],state='ARCHIVED',version='1.0',historical_state=state,
                digest=inv['digest'],current_acceptance=False)

def new_record(inv):
    return dict(id=secrets.token_hex(12),scope=SCOPE,inventory=inv,events=[])

def replay(rec,inv):
    require(rec['inventory']==inv and rec['scope']==SCOPE,'Candidate changed. Start a new review.')
    state='BLOCKED' if not inv['ok'] else ('WAITING_CRITICAL' if inv.get('critical') else 'WAITING_VERIFY')
    prev=digest([rec['id'],inv,SCOPE])
    for event in rec['events']:
        require(event['from']==state and event['previous']==prev)
        require(event['hash']==digest({k:v for k,v in event.items() if k!='hash'}))
        state=advance(state,event['action'])
        prev=event['hash']
    return state,prev

def read(uid):
    fd=os.open(path_for(uid),os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,'rb') as f:
        meta=os.fstat(fd)
        require(stat.S_ISREG(meta.st_mode) and meta.st_uid==os.getuid() and meta.st_nlink==1
                and not meta.st_mode & 0o077 and meta.st_size<250000)
        record=json.loads(f.read())
    require(record['id']==uid)
    return record

def view(rec,inv):
    state,previous=replay(rec,inv)
    result=dict(id=rec['id'],state=state,digest=inv['digest'],scope=SCOPE,events=rec['events'],
                errors=inv['errors'],request=previous)
    result['changed_roles']=inv.get('critical',[])
    if state=='WAITING_CRITICAL':
        result['decision']='Role instructions differ from the release. Inspect the named files before including them. Decline to keep the prior release.'
    if state=='WAITING_ACCEPTANCE':
        result['decision']='Accept this exact local release only. No deployment, remote calls or Walk authorization.'
    if state not in END:
        result['command']='python3 -I -B crawl/main.py review '+rec['id']
    return result

def commit(uid,token,action,note):
    with lock():
        rec=read(uid)
        inv=snapshot()
        state,previous=replay(rec,inv)
        require(previous==token,'Another decision already consumed this request')
        advance(state,action)
        require(isinstance(note,str) and note.isprintable() and 3<=len(note.strip())<=300,'Use 3–300 printable characters')
        event=dict(previous=previous,operator='offline-checks' if action=='VERIFY' else pwd.getpwuid(os.getuid()).pw_name,
                   at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                   action=action,evidence=note,**{'from':state})
        event['hash']=digest(event)
        rec['events'].append(event)
        result=view(rec,inv)
        store(rec)
        return result

def verify(current):
    require(current['state']=='WAITING_VERIFY','Verification is not due')
    require(snapshot()['digest']==current['digest'],'Candidate changed before verification')
    suites=[['-c','import sys,unittest;sys.path.insert(0,"crawl");unittest.main(module=None,argv=["unittest","test_inventory","test_cli","test_gates","test_behavior","-v"])']]
    require((ROOT/'behavioral-tests/test_runner.py').is_file(),'Required offline suite missing')
    suites.append(['-c','import sys,runpy;sys.path.insert(0,"behavioral-tests");runpy.run_path("behavioral-tests/test_runner.py",run_name="__main__")'])
    results=[]
    for expected,suite in zip((load_baseline()['crawl_tests'],load_baseline()['runner_tests']),suites):
        run=subprocess.run([sys.executable,'-I','-B',*suite],cwd=ROOT,stdin=subprocess.DEVNULL,
                           capture_output=True,timeout=120)
        data=run.stdout+run.stderr
        counts=re.findall(rb'Ran (\d+) tests?',data)
        require(run.returncode==0 and counts and int(counts[-1])==expected and data.strip().endswith(b'OK'),
                'Verification failed or incomplete. Run the documented test commands to diagnose.')
        results.append(counts[-1].decode()+' passed')
    return commit(current['id'],current['request'],'VERIFY',', '.join(results)+' on '+current['digest'])

def decide(current):
    state=current['state']
    if state not in ('WAITING_ACCEPTANCE','WAITING_CRITICAL') or not all(
            stream.isatty() for stream in (sys.stdin,sys.stdout,sys.stderr)):
        return current,2
    print('\n'+current['scope']+'\nRun '+current['id']+' · '+state+'\nSHA-256 '+current['digest'],file=sys.stderr)
    if current['changed_roles']:
        print('Changed role files:',', '.join(current['changed_roles']),file=sys.stderr)
    for event in current['events']:
        print(event['action'],json.dumps(event['evidence']),file=sys.stderr)
    print(current['decision'],file=sys.stderr)
    if state=='WAITING_ACCEPTANCE':
        print('10 roles · 41 manual routes · offline tests only. Live Copilot behavior unverified. Trusted local account required.',file=sys.stderr)
    verb='ACCEPT' if state=='WAITING_ACCEPTANCE' else 'INCLUDE'
    started=time.monotonic()
    print(f'Type {verb} or DECLINE. Enter pauses. Expires in 5 minutes.',file=sys.stderr)
    try:answer=input().strip()
    except EOFError:return current,2
    if not answer:return current,2
    require(answer in (verb,'DECLINE'),'Incorrect confirmation. Nothing recorded.')
    require(time.monotonic()-started<300,'Prompt expired. No decision recorded.')
    return commit(current['id'],current['request'],answer,'Operator selected '+answer+' for '+current['digest']),0

def main():
    os.umask(0o077)
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['check','start','status','next','verify','review'])
    parser.add_argument('id',nargs='?')
    args=parser.parse_args()
    cmd=args.command
    require(cmd=='review' or (args.id is None)==(cmd in ('check','start')),'Check command and review ID')
    require(set(BRIEFS)==set(POLICY),'Missing role brief')
    if cmd=='check':
        result=snapshot()
        code=0 if result['ok'] else 1
    else:
        with lock():
            inv=snapshot()
            if cmd=='start' or (cmd=='review' and not args.id):
                rec=new_record(inv)
                require(not path_for(rec['id']).exists())
                store(rec)
            else:
                rec=read(args.id)
                if rec.get('scope')==LEGACY:
                    require(cmd=='status','Archived review. Start a new review for this release.')
                    print(json.dumps(historical(rec),indent=2))
                    return 0
            result=view(rec,inv)
        code=0
        if cmd=='verify':result=verify(result)
        if cmd in ('next','review'):
            while result['state'] not in END:
                if result['state']=='WAITING_VERIFY':
                    if cmd=="next" and not sys.stdin.isatty():code=2;break
                    result=verify(result)
                else:
                    result,code=decide(result)
                if code or cmd=='next':break
        if result['state'] in ('REJECTED','BLOCKED'):code=1
    print(json.dumps(result,indent=2))
    return code

if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,KeyError,TypeError,IndexError,OSError,EOFError,KeyboardInterrupt,subprocess.TimeoutExpired) as exc:
        print(json.dumps({'state':'STOPPED','error':str(exc) if type(exc)==ValueError else 'Cannot safely complete this request'}))
        sys.exit(2)
