"""Reproduce the security correction from the reviewed Walk 2.1.2 baseline."""
from pathlib import Path
import sys, json, os, hashlib, stat, tempfile
HERE=Path(__file__).resolve().parent
BASE=Path.home()/'Documents/Codex/Walk-Local-2.1.2'
ROOT=BASE.with_name('Walk-Local-2.1.2-guard')
DEV=Path('/Volumes/dev/development')
WS=DEV/'forgemind/ForgeMind.code-workspace'
BEFORE='48641633370117c6343456342851133ebf23215383d70b1ed84b5651ab2b3523'
DISABLED='a24e41a1695b4b672b155ebc4218e64f0ba885297e68c05b4c0aea6ec6617815'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x,sort=True):return (json.dumps(x,sort_keys=sort,ensure_ascii=False,indent=2)+'\n').encode()
def prepare():
    key=BASE/'checks/walk.py'
    need(key.resolve()==key and sha(key.read_bytes())=='6adc9750466efbd5cb2c30c097ae1e1fcded6ed33775621d352dc7f42d64506c','Check baseline')
    sys.path.insert(0,str(key.parent))
    import walk as w
    source=w.inputs()
    need(w.verify(w.ROOM,w.render())=='834b1885784ee8638c3e8ce251760d5b050623acc7f7fd48072fa41da476b0ae','Original profile mismatch')
    roles={}
    for role in ['Compass',*w.SKILLS]:
        body=source['agents/'+role.lower()+'.agent.md'].split('\n---\n',1)[1]
        guide=source['forgemind/.github/role-guides/'+role.lower()+'.md']
        roles[role]=dict(body=body+'\n\n## ForgeMind\n'+guide,tools=[],agents=list(w.SKILLS) if role=='Compass' else [])
    contracts=DEV/'forgemind/specs/001-local-print/contracts/m0-scope.json'
    scope=w.safe(contracts.parent,contracts.name,'cce2499a3a130f17504f952feaa089e0d7a8664ca25414b728b47b47e46c44bc')
    selected={k:v for k,v in json.loads(scope)['tasks'].items() if k in w.READY}
    context=w.packet(source)+'\nM0 development scope contract (version 1, excerpt of current task rows). Each task maps explicit identifiers to partial. AT identifiers are acceptance scenarios. All other identifiers are SHALL clauses. A negative fixture changes a synthetic copy only. Never claim that a link is missing from the installed manifest or that CI ran.\n'+json.dumps(selected)
    profile=enc(dict(permissions='advisory-no-tools',source='internal-walk-212',roles=roles,packet=context))
    pins={str(DEV/('shared-copilot/'+k if k.startswith('agents/') else k)):sha(v.encode()) for k,v in source.items()}
    pins[str(DEV/'forgemind/.vscode/settings.json')]='fb88f224386a9b0e64e2e04b6868f8ea9f6db326ac81c271273ca161f9acc852'
    pins[str(DEV/'forgemind/.vscode/tasks.json')]='47bff46e303e485faf9acbdc7e7ce6909027119768b6d575dc99483ddabf9f58'
    pins[str(contracts)]=sha(scope)
    raw=WS.read_bytes()
    obj=json.loads(raw)
    if sha(raw)==BEFORE:del obj['settings']['chat.agentFilesLocations']['~/Documents/Codex/Walk-Local-2.1.2/ForgeMind']
    else:obj.pop('tasks',None)
    need(sha(enc(obj,False))==DISABLED,'Unexpected base workspace')
    jobs=[]
    for action,label in [('ask','Walk 2.1.2 - Ask Compass (guarded)'),('verify','Walk 2.1.2 - Verify Compass safeguards')]:
        jobs.append(dict(label=label,type='process',command='/usr/bin/python3',
            args=['-I','-B',str(ROOT/'bin/guard.py'),action,'$'+'{workspaceFolder:forgemind}','$'+'{workspaceFolder:shared-copilot}'],
            options=dict(cwd=str(ROOT/'bin')),problemMatcher=[],runOptions=dict(instanceLimit=1,reevaluateOnRerun=True),
            presentation=dict(reveal='always',focus=True,panel='dedicated',clear=True,echo=False,showReuseMessage=False)))
    obj['tasks']=dict(version='2.0.0',tasks=jobs)
    new=enc(obj,False)
    pins[str(WS)]=sha(new)
    for k,d in pins.items():
        if k!=str(WS):need(sha(Path(k).read_bytes())==d,'File drift')
    need(sha(raw) in (BEFORE,DISABLED) or raw==new,'Conflicting changes')
    script=(HERE/'guard.py').read_text()
    for marker,value in [('__POLICY_HASH__',sha(profile)),('__INPUT_HASH__',sha(enc(pins)))]:
        need(script.count(marker)==1,'Check source template')
        script=script.replace(marker,value)
    files={'guard.py':script.encode(),'test_guard.py':(HERE/'test_guard.py').read_bytes(),'policy.json':profile,'inputs.json':enc(pins)}
    files['files.json']=enc({k:sha(v) for k,v in files.items()})
    return files,new
def switch(blob,expected):
    need(WS.resolve()==WS and WS.stat().st_nlink==1 and sha(WS.read_bytes()) in expected,'Preserve unexpected changes')
    with tempfile.NamedTemporaryFile(dir=WS.parent,delete=False) as f:f.write(blob)
    tmp=Path(f.name)
    tmp.chmod(stat.S_IMODE(WS.stat().st_mode))
    need(tmp.read_bytes()==blob and sha(WS.read_bytes()) in expected,'Workspace changed')
    os.replace(tmp,WS)
    need(WS.read_bytes()==blob,'Workspace write')
def build():
    files,new=prepare()
    act=sys.argv[1]
    if act=='stage':
        dest=HERE.parent/'stage'
        dest.mkdir(exist_ok=True,mode=0o700)
        for k,v in files.items():(dest/k).write_bytes(v)
        (HERE.parent/'guarded.code-workspace').write_bytes(new)
    elif act=='install':
        ROOT.mkdir(mode=0o700)
        (ROOT/'records').mkdir(mode=0o700)
        (ROOT/'bin').mkdir(mode=0o700)
        for k,v in files.items():
            p=ROOT/'bin'/k
            with p.open('xb') as f:f.write(v)
            p.chmod(0o400)
    elif act in ['enable','disable','verify']:
        for k,v in files.items():
            p=ROOT/'bin'/k
            need(p.resolve()==p and p.read_bytes()==v and stat.S_IMODE(p.stat().st_mode)==0o400,'Internal release changed')
        if act=='enable':switch(new,[BEFORE,DISABLED])
        elif act=='disable':
            obj=json.loads(new)
            del obj['tasks']
            plain=enc(obj,False)
            need(sha(plain)==DISABLED,'Restore check')
            switch(plain,[sha(new)])
        else:need(new==WS.read_bytes(),'Workspace changed')
    else:raise ValueError('stage, install, enable, verify or disable required')
    print(act,'· workspace',sha(new),'· release',sha(files['files.json']))
if __name__=='__main__':build()
