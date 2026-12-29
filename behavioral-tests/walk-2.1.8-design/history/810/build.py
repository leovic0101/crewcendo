import json,os,sys,sqlite3,zipfile,hashlib,stat
from pathlib import Path as P
here=P(__file__).resolve().parent
prev=P.home()/'Documents/Codex/Walk-Copilot-2.1.7-728'
base=prev.parent/'Walk-Copilot-2.1.8-810'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(x):
    if not x:raise ValueError('unverified input')
def build():
    src=prev/'bin'
    raw=(src/'files.json').read_bytes()
    need(sha(raw)=='fce31d15c7ad92fd3b85deadf00a952954fc118ac7509094faa866922f2b6463')
    old=json.loads(raw)
    for k,h in old.items():need(sha((src/k).read_bytes())==h)
    files={k:(src/k).read_bytes() for k in ['policy.json','inputs.json']}
    for k,h in json.loads(files['inputs.json']).items():need(P(k).resolve()==P(k) and sha(P(k).read_bytes())==h)
    for n in ['flow','permit','broker','intake']:files[n+'.py']=(here/(n+'.py')).read_bytes()
    files['design.md']=(here/'design.md').read_bytes()
    center=(src/'center.py').read_text()
    center=center[:center.index('def package(')]+center[center.index('def connect('):center.index('def controls(')]
    files['center.py']=center.replace('import guard as g, source as src','import guard as g').replace('2.1.5','2.1.8').encode()
    s=(src/'guard.py').read_text()
    s=s[:s.index('def model_check')]+s[s.index('def obj('):s.index('STR={')]+s[s.index('class Journal:'):s.index('class Local:')]
    names=sorted(list(files)+['guard.py'])
    s=s[:s.index('    exact(files,')]+'    exact(files,'+repr(names)+')\n'+s[s.index('    need({p.name for p in BIN'):]
    files['guard.py']=s.replace(prev.name,base.name).encode()
    for k,v in files.items():
        if k.endswith('.py'):compile(v,k,'exec')
    files['files.json']=(json.dumps({k:sha(v) for k,v in files.items()},sort_keys=True,indent=2)+'\n').encode()
    return files
def vsix(files):
    old=prev/'walk-team-2.1.7.vsix'
    need(sha(old.read_bytes())=='8acc96706b512396b18018b379e6277a713f75f87336ba08a3fd2efd7c9c0e3e')
    with zipfile.ZipFile(old) as z:
        manifest=z.read('extension.vsixmanifest').decode().replace('walk-team','walk-design').replace('2.1.728','2.1.810').replace('Walk Team','Walk Design')
        return {'[Content_Types].xml':z.read('[Content_Types].xml'),'extension.vsixmanifest':manifest.encode(),'extension/package.json':(here/'package.json').read_bytes(),'extension/extension.js':(here/'extension.js').read_bytes().replace(b'BUILD_DIGEST',sha(files['files.json']).encode())}
def main(mode):
    os.umask(0o077)
    files=build();archive=vsix(files)
    path=base/'walk-design.vsix'
    if mode=='install':
        base.mkdir(mode=0o700)
        for folder in ['bin','records','private','packages','reports']:(base/folder).mkdir(mode=0o700)
        for k,v in files.items():
            p=base/'bin'/k
            with p.open('xb') as f:f.write(v)
            p.chmod(0o400)
        db=sqlite3.connect(base/'private/decisions.db')
        db.execute((here/'schema.sql').read_text());db.commit();db.close()
        with zipfile.ZipFile(path,'x',compression=zipfile.ZIP_DEFLATED) as z:
            for k,b in archive.items():z.writestr(k,b)
    for k,v in files.items():
        p=base/'bin'/k
        need(p.resolve()==p and p.read_bytes()==v and stat.S_IMODE(p.stat().st_mode)==0o400)
    with zipfile.ZipFile(path) as z:need(set(z.namelist())==set(archive) and all(z.read(k)==b for k,b in archive.items()))
    if mode=='installed':
        ext=P.home()/'.vscode/extensions/shared-copilot-local.walk-design-2.1.810'
        need((ext/'extension.js').read_bytes()==archive['extension/extension.js'])
        meta=json.loads((ext/'package.json').read_bytes());meta.pop('__metadata',None)
        need(meta==json.loads(archive['extension/package.json']))
    print('Runtime',sha(files['files.json']),'VSIX',sha(path.read_bytes()))
if __name__=='__main__':main(sys.argv[1])
