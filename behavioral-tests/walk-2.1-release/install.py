from pathlib import Path
import os,json,sys,hashlib,tempfile,copy,stat
home=Path.home()/'Documents/Codex'
old=home/'Walk-Local-2.1.2-guard'
here=Path(__file__).resolve().parent
fm=Path('/Volumes/dev/development/forgemind')
ws=fm/'ForgeMind.code-workspace'
sha=lambda b:hashlib.sha256(b).hexdigest()
def require(b):
    if not b:raise ValueError('Review release or workspace drift')
def enc(x):return (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode()
def build(version):
    base=home/('Walk-Local-'+version)
    raw=(here/'original.json').read_bytes()
    require(sha(raw)=='edada569aad4f9534cfbdef3bea8874c659e2ff77720670bd04e3acac6185899')
    data=json.loads(raw)
    jobs=data['tasks']['tasks']
    jobs.append(copy.deepcopy(jobs[0]))
    jobs[-1].update(label='Walk 2.1.3 - Create Spec Kit package')
    jobs[-1]['args'][3]='package'
    if version.startswith('2.1.4'):
        jobs.append(copy.deepcopy(jobs[0]))
        jobs[-1].update(label='Walk 2.1.4 - Verify and repair draft')
        jobs[-1]['args'][3]='inspect'
    for j in jobs:
        j['args'][2]=str(base/'bin'/('guard.py' if j['args'][3] in ['ask','verify'] else 'planner.py'))
        j['options']['cwd']=str(base/'bin')
    new=enc(data)
    original=(old/'bin/files.json').read_bytes()
    require(sha(original)=='83b229f851732b0f8c71458fbf9c38bed049da4c67363b79a06f9472408c2479')
    files={}
    for name,digest in json.loads(original).items():
        files[name]=(old/'bin'/name).read_bytes()
        require(sha(files[name])==digest)
    pins=json.loads(files['inputs.json'])
    pins[str(ws)]=sha(new)
    for name,d in zip(['checklist','plan','spec','tasks'],['3fa7d8267819aa6adaa8071e166097b71f9fd2f47c68a4762eef791ccf2d3e41','1e8d2550797ace61132f1ef3c01fa6b5d9801b443c3b42a08b14ee145db6aa8e','c41b618b8fcaf18fa73754a815b0a85c1a6fd2260c195607df485c23233939ac','ab796a81033602ed0f55e372e171019a7fb6b2802569439678382cd738f67ee0']):
        pins[str(fm/'.specify/templates'/(name+'-template.md'))]=d
    for k,d in pins.items():
        if k!=str(ws):require(Path(k).resolve()==Path(k) and sha(Path(k).read_bytes())==d)
    code=files['guard.py'].decode().replace(old.name,base.name).replace("'policy.json','inputs.json']","'policy.json','inputs.json','planner.py']")
    code=code.replace(sha(files['inputs.json']),sha(enc(pins)))
    files.update({'inputs.json':enc(pins),'guard.py':code.encode(),'planner.py':(here/('planner'+{'2.1.3':'3','2.1.3.1':'31','2.1.4':'4','2.1.4.1':'41'}[version]+'.py')).read_bytes()})
    files['files.json']=enc({k:sha(v) for k,v in files.items()})
    return base,files,new
if __name__=='__main__':
    action,v=sys.argv[1:]
    require(v in ['2.1.3','2.1.3.1','2.1.4','2.1.4.1'])
    base,files,new=build(v)
    prev=(here/'original.json').read_bytes() if v=='2.1.3' else build('2.1.3' if v=='2.1.3.1' else '2.1.3.1' if v=='2.1.4' else '2.1.4')[2]
    if action=='install':
        base.mkdir(mode=0o700)
        for name in ['bin','records','packages']:(base/name).mkdir(mode=0o700)
        for name,b in files.items():
            p=base/'bin'/name
            with p.open('xb') as f:f.write(b)
            p.chmod(0o400)
    for name,b in files.items():
        p=base/'bin'/name
        require(p.resolve()==p and p.read_bytes()==b and stat.S_IMODE(p.stat().st_mode)==0o400)
    if action in ['enable','rollback']:
        a,b=(prev,new) if action=='enable' else (new,prev)
        require(ws.resolve()==ws and ws.stat().st_nlink==1 and ws.read_bytes()==a)
        with tempfile.NamedTemporaryFile(dir=ws.parent,delete=False) as f:f.write(b)
        tmp=Path(f.name)
        tmp.chmod(stat.S_IMODE(ws.stat().st_mode))
        require(tmp.read_bytes()==b and ws.read_bytes()==a)
        os.replace(tmp,ws)
        require(ws.read_bytes()==b)
    elif action=='verify':require(ws.read_bytes()==new)
    else:require(action=='install')
    print(action,v,sha(files['files.json']),sha(new))
