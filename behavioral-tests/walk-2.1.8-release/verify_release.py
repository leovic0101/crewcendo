"""Read-only verification of the Walk 2.1.8 local orchestration demonstration."""
import hashlib,json,sqlite3,subprocess,sys
from pathlib import Path
from contextlib import closing
ROOT=Path('/Volumes/dev/development/shared-copilot')
TEST=ROOT/'behavioral-tests/walk-2.1.8-design'
BASE=Path.home()/'Documents/Codex/Walk-Copilot-2.1.8-815'
RUN='dd501e994b3d4977a6e764498e214c14'
EVIDENCE='b3c2fae9e8aac520f0922ef1b16840b8ee0d7b7fb24299b0aab56a77c750d2af'
RUNTIME='9da5816cdab165499dfb5b2288bf93e0518bb6f0cde3cdafeccaa9bf7835d279'
VSIX='e02bdf33b5be15f251b271c76f4f663949581b341d87216674416678005bf683'
def require(ok,reason):
    if not ok:raise ValueError(reason)
def sha(p):
    require(p.resolve()==p and p.is_file(),'file identity')
    return hashlib.sha256(p.read_bytes()).hexdigest()
def check(m):
    require((m['work'],m['runtime'],m['vsix'],m['evidence'])==(RUN,RUNTIME,VSIX,EVIDENCE),'changed release evidence')
    require(m['extension']=='2.1.815' and m['version']=='2.1.8' and m['status']=='Hold','changed design status')
    require([x['role'] for x in m['dispatch']]==['Compass','Probe','Bastion','Atlas','Sentinel','Compass'],'wrong route')
def verify():
    require(sys.flags.isolated and not sys.flags.optimize and sys.dont_write_bytecode,'Use /usr/bin/python3 -IB')
    m=json.loads((TEST/'results.json').read_bytes())
    check(m)
    require(sha(BASE/'bin/files.json')==RUNTIME and sha(BASE/'walk-design.vsix')==VSIX,'installation changed')
    for name in ['build.py','audit.py']:
        subprocess.run([sys.executable,'-IB',str(TEST/name)]+(['installed'] if name=='build.py' else []),cwd=TEST,check=True)
    with closing(sqlite3.connect((BASE/'private/decisions.db').as_uri()+'?mode=ro',uri=True)) as db:
        require(db.execute('pragma integrity_check').fetchall()==[('ok',)],'ledger integrity')
        require(db.execute('select count(*) from decisions').fetchone()==(0,),'unexpected design decision')
    rows=list(map(json.loads,(BASE/'records'/(RUN+'.jsonl')).read_bytes().splitlines()))
    require([r['authorization']['input'] for r in rows[1:-1:2]]==[x['input'] for x in m['dispatch']],'dispatch changed')
    answers=[r['answer'] for r in rows[2:-1:2]]
    require([a.get('status',a.get('disposition')) for a in answers[1:]]==['HOLD','CLEAR','HOLD','HOLD','HOLD'],'lost dissent')
    for k in ('runtime','work','vsix','evidence','status','dispatch'):
        try:check(dict(m,**{k:None if k!='dispatch' else []}))
        except ValueError:continue
        raise ValueError('mutation accepted')
    print('PASS Walk orchestration evidence | ForgeMind Hold | 0 work decisions | no approval recorded by this check')
if __name__=='__main__':verify()
