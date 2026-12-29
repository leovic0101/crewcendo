from pathlib import Path
import hashlib,sys,json,os,tempfile,stat,copy
here=Path(__file__).resolve().parent
home=Path.home()/'Documents/Codex'
old=home/'Walk-Local-2.1.4.1'
fm=Path('/Volumes/dev/development/forgemind')
ws=fm/'ForgeMind.code-workspace'
feature=fm/'specs/001-local-print'
def need(x):
    if not x:raise ValueError('unexpected release or input change')
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode()
def build(v):
    base=home/('Walk-Local-2.1.4.'+v)
    raw=(here/'before.json').read_bytes()
    need(sha(raw)=='2b5f0cb038e4e4528a43c6e0f4f1ce81f46907702c9645c7e404e06a9b2ba6ca')
    jobs=json.loads(raw.replace(str(old).encode(),str(base).encode()))
    tasks=jobs['tasks']['tasks']
    for name,label in [('discover','Find and propose source fix')]+([('review','Replay and review source fix')] if v not in ('2','5','6','7') else []):
        job=copy.deepcopy(tasks[-1])
        if v=='7':label='Forge - Implement validation for parsed cases'
        if v=='6':label='Forge - Correct rejected source proposal'
        if v=='5':label='Reproduce Probe finding and ask Forge'
        job['label']='Walk 2.1.4 - '+label
        job['args'][2:4]=[str(base/'bin/source.py'),name]
        tasks.append(job)
    new=enc(jobs)
    manifest=(old/'bin/files.json').read_bytes()
    need(sha(manifest)=='ff51caf43fa00a37365fe0225121324841977db829973110f067dc2f5008eba8')
    files={}
    for name,h in json.loads(manifest).items():
        files[name]=(old/'bin'/name).read_bytes()
        need(sha(files[name])==h)
    pins=json.loads(files['inputs.json'])
    pins[str(ws)]=sha(new)
    pins[str(feature/'VALIDATION.md')]='4b57a8460b1f0962944a547ae8f08906c46a44969bcf45652932a00738e171c8'
    if v!='2':
        for k,h in json.loads((here/('pins'+v+'.json')).read_text()).items():pins[str(feature/k)]=h
    code=files['guard.py'].decode().replace(old.name,base.name).replace("'planner.py']","'planner.py','source.py']").replace(sha(files['inputs.json']),sha(enc(pins)))
    files['planner.py']=files['planner.py'].replace(b'roots=[b for b in (g.BASE,',b"roots=[b for b in (g.BASE,g.BASE.parent/'Walk-Local-2.1.4.1',")
    files.update({'inputs.json':enc(pins),'guard.py':code.encode(),'source.py':(here/('source'+v+'.py')).read_bytes()})
    files['files.json']=enc({k:sha(b) for k,b in files.items()})
    return base,files,new
def replace(path,a,b):
    need(path.resolve()==path and path.stat().st_nlink==1 and path.read_bytes()==a)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:f.write(b)
    tmp=Path(f.name)
    tmp.chmod(stat.S_IMODE(path.stat().st_mode))
    need(tmp.read_bytes()==b and path.read_bytes()==a)
    os.replace(tmp,path)
    need(path.read_bytes()==b)
if __name__=='__main__':
    action,v=sys.argv[1:]
    need(v in ('2','3','4','5','6','7','8','9','10','11','12'))
    base,files,new=build(v)
    prev=(here/'before.json').read_bytes() if v=='2' else build(str(int(v)-1))[2]
    if action=='install':
        base.mkdir(mode=0o700)
        for d in ('bin','records','packages'):(base/d).mkdir(mode=0o700)
        if (here/('review'+v)).exists():
            (base/'evidence').mkdir(mode=0o700)
            for item in (here/('review'+v)).iterdir():
                dest=base/'evidence'/item.name
                with dest.open('xb') as f:f.write(item.read_bytes())
                dest.chmod(0o400)
        for k,b in files.items():
            p=base/'bin'/k
            with p.open('xb') as f:f.write(b)
            p.chmod(0o400)
    for k,b in files.items():
        p=base/'bin'/k
        need(p.resolve()==p and p.read_bytes()==b and stat.S_IMODE(p.stat().st_mode)==0o400)
    if action=='enable':replace(ws,prev,new)
    elif action=='rollback':replace(ws,new,prev)
    elif action=='verify':need(ws.read_bytes()==new)
    else:need(action=='install')
    print(action,base,sha(files['files.json']))
