"""Opt a known ForgeMind workspace into the restricted review roles. Preserve other settings."""
import sys, json, os, tempfile, argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build as b
NAME='forgemind/ForgeMind.code-workspace'
ENTRY='~/Documents/Codex/Walk-Local-2.1.1/ForgeMind/ForgeMind'
AFTER='c98d9c7950cc6ce03a323c9152dfe4ac2c25167f130664c3dea55564a4fe9717'
def update(old,action):
    original=json.loads((b.HERE/'inputs.json').read_text())[NAME]
    b.require(action in ('enable','restore'),'Invalid operation')
    b.require(b.digest(old)==(original if action=='enable' else AFTER),'Workspace changed. Review the diff, do not overwrite.')
    token=b'"../shared-copilot/agents": true'
    extra=token+b',\n      '+json.dumps(ENTRY).encode()+b': true'
    data=old.replace(token,extra) if action=='enable' else old.replace(extra,token)
    b.require(b.digest(data)==(AFTER if action=='enable' else original),'Unexpected result')
    return data
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['enable','restore','verify'])
    action=parser.parse_args().action
    if action!='restore':b.verify(b.INSTALL/'ForgeMind',b.render('ForgeMind'))
    target=b.DEV/NAME
    if action=='verify':
        b.checked(b.DEV,NAME,AFTER)
        print('ForgeMind review location verified');return
    b.require(target.resolve()==target and target.is_file() and target.stat().st_nlink==1,'Invalid workspace path')
    original=target.read_bytes()
    new=update(original,action)
    with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as t:
        t.write(new)
    os.chmod(t.name,target.stat().st_mode & 0o777)
    b.checked(b.DEV,NAME,b.digest(original))
    os.replace(t.name,target)
    b.checked(b.DEV,NAME,b.digest(new))
    print('Verified ForgeMind workspace',action,b.digest(new))
if __name__=='__main__':
    try:main()
    except (OSError,ValueError) as exc:sys.exit('BLOCKED: '+str(exc))
