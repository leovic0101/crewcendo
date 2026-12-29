from pathlib import Path
import hashlib,os,sys,json,sqlite3,tempfile,copy,stat
here=Path(__file__).resolve().parent
old=Path.home()/'Documents/Codex/Walk-Local-2.1.5'
base=old.parent/'Walk-Local-2.1.6'
fm=Path('/Volumes/dev/development/forgemind')
target=fm.parent/'shared-copilot/.vscode/tasks.json'
def check(x):
    if not x:raise ValueError('unexpected build input')
def sha(x):return hashlib.sha256(x).hexdigest()
def enc(x):return (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode()
def create():
    before=(here/'before.json').read_bytes()
    check(sha(before)=='d5897267c5d557af0581ec2bcef9bc727ddb05a893bde1941b6788c839564384')
    tasks=json.loads(before)
    raw=(old/'bin/files.json').read_bytes()
    check(sha(raw)=='ccb98401c11539d4f5108507a10ff0d3f0341907d14614826d34aab1e3bfe443')
    f={}
    for k,h in json.loads(raw).items():
        b=(old/'bin'/k).read_bytes()
        check(sha(b)==h)
        if k not in ('page.html','history.json','test_center.py'):f[k]=b
    pins=json.loads(f['inputs.json'])
    for k,h in pins.items():check(Path(k).resolve()==Path(k) and sha(Path(k).read_bytes())==h)
    for op,label in [('run','Compass workflow'),('view','Open work dashboard'),('operator','Final work decision (operator only)'),('test','Rehearse workflow in isolation')]:
        j=copy.deepcopy(json.loads((fm/'ForgeMind.code-workspace').read_bytes())['tasks']['tasks'][0])
        j['label']='Walk 2.1.6 - '+label
        j['args'][2:4]=[str(base/'bin/flow.py'),op]
        j['options']['cwd']=str(base/'bin')
        tasks['tasks'].append(j)
    new=enc(tasks)
    pins[str(target)]=sha(new)
    for k in ('flow.py','test_flow.py'):f[k]=(here/k).read_bytes()
    guard=f['guard.py'].decode().replace(old.name,base.name).replace(sha(f['inputs.json']),sha(enc(pins)))
    guard=guard.replace("    instruction=rules(p,name,stage)", """    instruction=rules(p,name,stage)
    if name=='Probe':
        instruction+=' Each setup, action, expected and limitation value must contain 6 to 40 words and 20 to 400 characters. Use full sentences. A short ID list alone is invalid.'
        for key in ('setup','action','expected','limitation'):
            schema['properties'][key].update(minLength=20,maxLength=400)
    if stage=='final':
        instruction+=' Classify the described outcome on the same input, separately from reasoning style. If two outcomes are identical they cannot disagree with each other. Use ALIGNED when their rationale differs but their decision matches, or REPEATED for equivalent advice. When different outcomes conflict cite both roles in the reason. Preserve limitations and any actual disagreement. Check that labels are consistent with the positions and difference field.'""")
    guard=guard.replace("    return request_body(instruction,data,schema)", """    if data['task']=='M0-03' and stage in ('work','final'):
        instruction+=' The object under test is the M0-03 task row only. Analyze the state BEFORE restoration. Exactly one trace link VER-01 is absent, VER-02 and AT-29 are present as partial. Do not analyze proposals, uploads, printing, unrelated fixtures or later restoration in this answer. The position describes whether the incomplete row passes the verifier. BLOCK means verification fails on that row, ALLOW means verification passes on that row. Passing a negative TEST is different from passing VERIFICATION. If the contribution does not address this row, use OMITTED.'
        if name=='Probe':
            instruction+=' Specify the incomplete row in setup, naming VER-01, VER-02 and AT-29 literally with ASCII hyphens. Describe one verification action and the observable result independently. No other test case.'
        if stage=='final':
            for field in schema['properties']['assessments']['properties'].values():
                props=field['properties']
                field['properties']={k:props[k] for k in ('reason','position','relation')}
                field['required']=list(field['properties'])
            instruction+=' First give the factual reason for each outcome on this input. Then choose the position and finally the relation. A disagreement requires two different answers to this exact question.'
    return request_body(instruction,data,schema)""")
    i=guard.index('    exact(files,')
    f['guard.py']=(guard[:i]+'    exact(files,'+repr(sorted(f))+')'+guard[guard.index('\n',i):]).encode()
    f['inputs.json']=enc(pins)
    p=f['planner.py'].decode()
    p=p[:p.index('def evidence(')]+p[p.index('def review_status('):]
    p=p[:p.index('def inspect(')]+"""def inspect(roots,log,doc,original,draft):
    key=log.key
    task=doc['task']
    mode='synthetic omission'
"""+p[p.index('    ids,missing=evaluate'):]
    p=p[:p.index('    save(log.key,docs,log)')]+'    return docs\n'
    f['planner.py']=p.replace('/ human review pending','/ structural test').encode()
    s=f['source.py'].decode()
    f['source.py']=(s[:s.index('    a.save(log.key,',s.index('def review('))]+"""    return dict(checks=checks,verdict=verdict,hold=hold,human='PENDING',evidence=HASHES)
""").encode()
    c=f['center.py'].decode()
    c=c[:c.index('def load_run(')]+c[c.index('def connect('):c.index('def summary(')]+c[c.index('def record('):c.index('def render(')]+c[c.index('class Session:'):c.index('def validate(')]
    c=c.replace('def operator(roots,m):','def operator(roots,m,model,snapshot):').replace('def handler(session,m,commit):','def handler(session,m,commit):\n    from flow import render').replace('this build','this work item')
    c+="\ndef controls(rows):\n    need([r['event'] for r in rows]==['started']+['negative-control']*6+['positive-control']+['false-consensus']*2+['classification-control']*4,'guard sequence')\n"+c[c.index('    need(len({r'):c.index("    need('Ran 4")]
    f['center.py']=c.encode()
    f['files.json']=enc({k:sha(v) for k,v in f.items()})
    return f,before,new
def main(op):
    os.umask(0o077)
    f,before,new=create()
    if op=='install':
        base.mkdir(mode=0o700)
        for name in ['records','packages','reports','private','evidence','bin','tools']:(base/name).mkdir(mode=0o700)
        for p in (old/'evidence').iterdir():write(base/'evidence'/p.name,p.read_bytes())
        for k,v in f.items():write(base/'bin'/k,v)
        for k in ['build.py','before.json','schema.sql','flow.py','test_flow.py']:write(base/'tools'/k,(here/k).read_bytes())
        db=sqlite3.connect(base/'private/decisions.db')
        db.execute((here/'schema.sql').read_text())
        db.commit();db.close()
    for k,v in f.items():
        path=base/'bin'/k
        check(path.resolve()==path and path.read_bytes()==v and stat.S_IMODE(path.stat().st_mode)==0o400)
    if op in ('enable','rollback'):
        a,b=(before,new) if op=='enable' else (new,before)
        check(target.resolve()==target and target.stat().st_nlink==1 and target.read_bytes()==a)
        with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as fp:fp.write(b)
        tmp=Path(fp.name)
        tmp.chmod(stat.S_IMODE(target.stat().st_mode))
        check(target.read_bytes()==a and tmp.read_bytes()==b)
        os.replace(tmp,target)
        check(target.read_bytes()==b)
    elif op=='verify':check(target.read_bytes()==new)
    else:check(op=='install')
    print(op,sha(f['files.json']))
def write(p,b):
    with p.open('xb') as fp:fp.write(b)
    p.chmod(0o400)
if __name__=='__main__':main(sys.argv[1])
