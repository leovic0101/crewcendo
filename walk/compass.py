"""Deterministic Compass coordinator. No model, shell or approval authority."""
import sys,json,re,argparse,subprocess,os,sqlite3,tempfile
from pathlib import Path
from contextlib import closing
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.insert(0,str(HERE))
import ledger as L
from prerequisites import inspect
FEATURE='001-queue-summary'
GATES={'research':'Scout','boundary':'Bastion','display':'Lens','design':'Atlas','implementation':'Forge','tests':'Probe','review':'Sentinel','guide':'Scribe','regression':'Anchor'}
EDGES={'design':['research','boundary','display'],'implementation':['design'],'tests':['implementation'],'review':['tests'],'guide':['review'],'regression':['guide']}
def check(ok,reason):
    if not ok:raise ValueError(reason)
def read(p):
    check(p.resolve()==p and p.is_file() and p.stat().st_size<=1000000,'Missing or unsafe '+p.name)
    return p.read_text()
def analyze(root):
    f=Path(inspect(root,FEATURE)['FEATURE_DIR'])
    content={k:read(f/(k+'.md')) for k in ('spec','plan','tasks','research','review','quickstart','checklists/requirements')}
    check(not any('[NEEDS CLARIFICATION' in x.upper() for x in content.values()),'Unresolved clarification. Prepare a decision report for material changes.')
    req=re.findall(r'^- (FR-\d{3}) SHALL .+$',content['spec'],re.M)
    check(len(req)==len(set(req)) and set(req)=={'FR-001','FR-002','FR-003','FR-004'},'Pilot requirement mismatch')
    checklist=content['checklists/requirements']
    check('- [ ]' not in checklist and all(r in content['plan'] and '- [x] '+r in checklist for r in req),'Coverage or readiness gap')
    jobs={}
    for line in content['tasks'].splitlines():
        if not line.strip() or line.startswith(('#','Format:')):continue
        check(line.startswith('- [ ] '),'Completion is derived from evidence only')
        key,owner,prior,r,effort,gate,goal=line[6:].split(' | ')
        check(re.fullmatch(r'T\d{3}',key) and key not in jobs and goal.strip() and r in req and re.fullmatch('[1-9][0-9]?',effort),'Invalid task or requirement')
        check(GATES.get(gate)==owner and ['Compass',owner] in L.ROUTES,'Owner or route denied')
        jobs[key]=dict(owner=owner,requires=[] if prior=='-' else prior.split(','),requirement=r,effort=int(effort),gate=gate,goal=goal)
    check(len(jobs)==len(GATES) and {t['gate'] for t in jobs.values()}==set(GATES) and {t['requirement'] for t in jobs.values()}==set(req),'Incomplete task coverage')
    levels=[];paths={}
    while len(paths)<len(jobs):
        ready=sorted(k for k,t in jobs.items() if k not in paths and set(t['requires'])<=paths.keys())
        check(ready,'Cycle or missing dependency')
        levels.append(ready)
        for k in ready:
            t=jobs[k];deps=t['requires']
            check(set(EDGES.get(t['gate'],[]))<={jobs[d]['gate'] for d in deps},'Required gate omitted')
            pts,seq=max([paths[d] for d in deps] or [(0,[])])
            paths[k]=(pts+t['effort'],seq+[k])
    pts,seq=max(paths.values())
    return dict(feature=FEATURE,jobs=jobs,waves=levels,critical_path=seq,effort_points=pts)
def fingerprint(root):
    manifest=json.loads(read(root/'walk/pilot.json'))
    for name,expected in manifest.items():
        p=root/name
        check(p.resolve()==p and p.is_file() and L.digest(p.read_bytes())==expected,'Candidate changed: '+name+'. Reconcile the plan and reviewed manifest.')
    return L.digest(L.encode(manifest).encode())
def suite(root,name,n):
    proc=subprocess.run([sys.executable,'-I','-B','walk/'+name],cwd=root,stdin=subprocess.DEVNULL,capture_output=True,timeout=100)
    data=proc.stdout+proc.stderr
    check(proc.returncode==0 and re.search(rb'Ran '+str(n).encode()+rb' tests? in ',data) and data.strip().endswith(b'OK'),name+' failed or incomplete. Run separately for details.')
    return f'{name}: {n} passed'
def gate(root,g):
    f=root/'specs'/FEATURE
    if g=='tests':return suite(root,'test_summary.py',4)
    if g=='regression':return ', '.join(suite(root,n,12) for n in ('test_walk.py','validate.py'))
    if g=='implementation':
        compile(read(root/'walk/summary.py'),'summary.py','exec')
        return 'summary.py compiled'
    file,terms={'research':('research',['Scout:','routes.json']),'boundary':('research',['Bastion:','corrupt']),'display':('research',['Lens:','identifiers']),'design':('plan',['FR-004','Recovery']),'review':('review',['Risk 1:','Risk 2:','Risk 3:','Improvement 1:','Improvement 2:','Improvement 3:']),'guide':('quickstart',['summary.py','integrity','recovery'])}[g]
    body=read(f/(file+'.md'))
    check(all(term in body for term in terms),'Missing '+g+' evidence')
    return file+'.md structure checked'
def rehearse(root,plan):
    # This is protocol verification, never an acknowledgment by a live agent.
    with tempfile.TemporaryDirectory(dir=root,prefix='.compass-fixture-') as tmp:
        with L.transaction(Path(tmp)/'state',True) as db:
            for wave in plan['waves']:
                for k in wave:
                    t=plan['jobs'][k]
                    code=L.digest(k.encode())[:24]
                    L.append(db,'offer',code,dict(sender='Compass',recipient=t['owner'],reference='TASK-'+k[1:].zfill(4),subject='evidence'))
                for k in wave:
                    L.append(db,'ack',L.digest(k.encode())[:24],plan['jobs'][k]['owner'])
            check(all(state=='ACKNOWLEDGED' for msg,state in L.verify(db)[1].values()),'Fixture handoff failed')
            return L.snapshot(db)['messages']

def execute(root,mode,runner=gate):
    candidate=fingerprint(root);plan=analyze(root)
    check(fingerprint(root)==candidate,"Plan inputs changed")
    if mode=='plan':return dict(plan,candidate=candidate)
    if mode in ('step','run'):
        check(rehearse(root,plan)==len(plan['jobs']),'Incomplete handoff rehearsal')
    folder=root/'.walk'/'compass'
    check(folder.resolve()==folder,'Unsafe state directory')
    folder.mkdir(parents=True,exist_ok=True,mode=0o700)
    path=folder/(candidate+'.sqlite3')
    L.check_path(path)
    for suffix in ['-journal','-wal','-shm']:L.check_path(Path(str(path)+suffix))
    order=[k for wave in plan['waves'] for k in wave]
    with closing(sqlite3.connect(str(path),timeout=10,isolation_level=None)) as db:
        db.execute('PRAGMA trusted_schema=OFF')
        db.execute('PRAGMA synchronous=FULL')
        db.execute('PRAGMA fullfsync=ON')
        db.execute('CREATE TABLE IF NOT EXISTS evidence(task TEXT PRIMARY KEY, result TEXT, at TEXT, seal TEXT)')
        check(db.execute('PRAGMA integrity_check').fetchall()==[('ok',)],'Run database damaged')
        advanced=False
        while True:
            db.execute('BEGIN IMMEDIATE')
            check(fingerprint(root)==candidate,'Stale candidate')
            rows=db.execute('SELECT * FROM evidence ORDER BY rowid').fetchall()
            head=candidate
            check([r[0] for r in rows]==order[:len(rows)],'Unexpected task order')
            for key,result,at,seal in rows:
                head=L.digest(L.encode([head,key,result,at]).encode())
                check(head==seal,'Altered evidence')
            if mode=='status' or len(rows)==len(order) or (mode=='step' and advanced):
                db.commit();break
            key=order[len(rows)];task=plan['jobs'][key]
            result=runner(root,task['gate'])
            check(fingerprint(root)==candidate,'Input drift during verification')
            at=L.now();seal=L.digest(L.encode([head,key,result,at]).encode())
            db.execute('INSERT INTO evidence VALUES(?,?,?,?)',(key,result,at,seal))
            db.commit();advanced=True
    done={k for k,*_ in rows}
    return dict(plan,candidate=candidate,status='VERIFIED_LOCAL' if len(rows)==len(order) else 'IN_PROGRESS',
                eligible=[k for k,t in plan['jobs'].items() if k not in done and set(t['requires'])<=done],
                evidence=rows,release_accepted=False,live_agents=False)
if __name__=='__main__':
    os.umask(0o077)
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['plan','step','run','status'])
    try:print(json.dumps(execute(ROOT,ap.parse_args().mode),indent=2))
    except (ValueError,KeyError,OSError,sqlite3.Error,subprocess.TimeoutExpired,TypeError) as e:sys.exit('BLOCKED: '+str(e))
