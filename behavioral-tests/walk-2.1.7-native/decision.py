"""Private one-trial operator entry point. Never invoked by the agents."""
from pathlib import Path
import sys,os,hashlib,json,sqlite3,html,tempfile
R=Path.home()/'Documents/Codex/Walk-Native-2.1.7'
T=R.parent/'Walk-Local-2.1.7/bin'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('Native review integrity or state check failed')
def pinned(p,h):
    need(p.resolve()==p and p.stat().st_nlink==1)
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def check():
    raw=pinned(T/'files.json','7526ea527d1a679d7815fe8d0bc4da2da31e78a054ee782b5570312de65d7dbd')
    for k,h in json.loads(raw).items():pinned(T/k,h)
    pins=pinned(R/'pins.json','c9d12462b9bd137d95f4b260ec3043322603ffec1c78dd7df60aa97287a9eeb8')
    for k,h in json.loads(pins).items():pinned(Path(k),h)
    for k,h in json.loads((T/'inputs.json').read_bytes()).items():pinned(Path(k),h)
    rows=pinned(R/'trial.jsonl','824f65870e9d6fdca5d49e8eacc50808fb79a6947ad9da4d46c31cbf57737926')
    report=pinned(R/'report.html','6322d197632ef33a17145add273cdefc4cf77a93c74b1df4ad48f56d85005326')
    need((R/'events').read_bytes().startswith(rows))
    seq=[json.loads(x) for x in rows.splitlines()][2:]
    need([x['event'] for x in seq]==['pre','post']*3+['stop'])
    need(all(x['ok'] and x['id']==sid for x in seq))
    for i,r in enumerate(['probe','forge','sentinel']):
        a,b=seq[2*i:2*i+2]
        need(a['target']==b['target']=='fm217-'+r and a['call']==b['call'])
    return sha(rows+pins+report),report
sid='b42e499af8b24f3f3e9e2490'
release='walk217-native-'+sid
os.umask(0o077)
need(sys.flags.isolated and sys.dont_write_bytecode and Path(__file__).resolve()==R/'decision.py')
check()
sys.path.insert(0,str(T))
import center as c
c.g.protected(R)
c.DB=R/'decision.db'
def model(_=None):
    evidence,report=check()
    with c.closing(c.connect(c.DB)) as db:row=c.decision(db,release)
    if row:need(row[1]==evidence and row[2]==sid)
    return dict(release=release,last={'key':sid},eligible=not row,evidence=evidence,page=report,state=row[3] if row else 'Pending')
def render(m,form=''):
    return m['page']+('<section><h2>Native review · '+m['state']+'</h2><code>'+m['evidence']+'</code></section>'+form).encode()
import flow
flow.render=render
if __name__=='__main__':
    need(sys.argv[1:] in (['status'],['operator']))
    m=model()
    print(m['state'],m['evidence'])
    if sys.argv[1]=='operator':
        c.operator([],m,model,lambda v:print('Decision status',v['state']))
