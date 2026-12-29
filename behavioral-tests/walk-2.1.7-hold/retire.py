"""Quarantine exactly the reviewed ForgeMind pilot. No enable path."""
import os,sys,hashlib,json,shutil
from pathlib import Path
D=Path.home()/'Documents/Codex/Walk-Hold-2.1.7'
N=D.parent/'Walk-Native-2.1.7'
A=Path('/Volumes/dev/development/forgemind/.github/agents')
names=['fm217-'+n+'.agent.md' for n in ('compass','probe','forge','sentinel')]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(x):
    if not x:raise ValueError('Unverified profile, manifest or archive')
def validate(folder):
    require(A.resolve()==A and folder.resolve()==folder)
    manifest=N/'pins.json'
    require(digest(manifest)=='c9d12462b9bd137d95f4b260ec3043322603ffec1c78dd7df60aa97287a9eeb8')
    pins=json.loads(manifest.read_bytes())
    for n in names:
        p=folder/(n+'.txt')
        require(p.resolve()==p and p.is_file() and p.stat().st_nlink==1 and digest(p)==pins[str(A/n)])
def verify():
    validate(D/'archive')
    for root in (A,A.parents[2]/'shared-copilot/agents',A.parents[2]/'shared-copilot/.github/agents',Path.home()/'.copilot/agents'):
        if root.exists():
            for p in root.rglob('*.agent.md'):
                require('fm217-' not in p.name.lower() and 'fm217-' not in p.read_text().lower())
    require(digest(N/'events')==digest(N/'trial.jsonl')=='824f65870e9d6fdca5d49e8eacc50808fb79a6947ad9da4d46c31cbf57737926')
    print('Pilot profiles absent from reviewed paths. Original profiles and event history verified.')
def retire():
    os.umask(0o077)
    folder=D/'archive'
    folder.mkdir(mode=0o700)
    for n in names:
        src=A/n
        require(src.resolve()==src and src.stat().st_nlink==1)
        if n==names[0]:
            require(digest(src)=='f991886e2bbfd376c936e6a6960a5466d671b421877ccc5842e1f0b52e203eae')
            shutil.copyfile(src,folder/'timeout-profile.txt')
            src=D/'accepted-profile.txt'
        dst=folder/(n+'.txt')
        shutil.copyfile(src,dst);dst.chmod(0o400)
    validate(folder)
    for n in names:
        src=A/n
        require(src.resolve()==src and src.read_bytes()==(folder/('timeout-profile.txt' if n==names[0] else n+'.txt')).read_bytes())
        src.unlink()
    verify()
if __name__=='__main__':
    if sys.argv[1:]==['retire']:retire()
    elif sys.argv[1:]==['verify']:verify()
    else:raise SystemExit('Specify verify or retire')
