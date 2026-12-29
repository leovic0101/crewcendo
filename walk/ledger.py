"""Local operator-mediated event store. No dispatch or command execution."""
import sqlite3,json,hashlib,os,re,datetime,secrets
from pathlib import Path
from contextlib import contextmanager,closing

def require(ok):
    if not ok:raise ValueError('Integrity, route or workflow check failed. Stop and verify the evidence.')
def digest(data):return hashlib.sha256(data).hexdigest()
def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
raw=Path(__file__).with_name('routes.json').read_bytes()
require(digest(raw)=='85d24d27c15f06b6eaf840616f2ad1bde3fec0167dbec63c8c4a1568b255adf2')
ROUTES=json.loads(raw)
DB='walk.sqlite3'
SCHEMA=[
'CREATE TABLE events(n INTEGER PRIMARY KEY, body TEXT NOT NULL, seal TEXT NOT NULL UNIQUE)',
'CREATE TABLE decisions(id TEXT, rev INTEGER, entry TEXT NOT NULL, phase TEXT NOT NULL, PRIMARY KEY(id,rev))',
'CREATE TABLE messages(id TEXT PRIMARY KEY, body TEXT NOT NULL, state TEXT NOT NULL)']
def check_path(p):
    require(p.resolve()==p and (not p.exists() or (p.is_file() and p.stat().st_nlink==1)))
def connect(p,new=False):
    check_path(p)
    for ext in ('-journal','-wal','-shm'):check_path(Path(str(p)+ext))
    db=sqlite3.connect(p.as_uri()+('?mode=rwc' if new else '?mode=rw'),uri=True,timeout=10,isolation_level=None)
    try:
        db.execute('PRAGMA trusted_schema=OFF')
        db.execute('PRAGMA synchronous=FULL')
        db.execute('PRAGMA fullfsync=ON')
        require(db.execute('PRAGMA journal_mode').fetchone()==('delete',))
        return db
    except BaseException:
        db.close();raise
def phase(item):
    return {None:'PENDING','DECLINE':'DECLINED'}.get(item['choice'],'DECIDED')
def transition(ds,ms,event):
    kind,key,x=event['type'],event['id'],event['data']
    if kind=='decision':
        require(re.fullmatch('DEC-[0-9]{4}',key))
        i=x['version'];old=ds.get((key,i))
        require(type(i)==int and 1<=i<=99 and ((key,i-1) in ds or i==1) and (key,i+1) not in ds)
        require(x['choice'] in (None,'A','B','C','D','E','DECLINE'))
        require(all(re.fullmatch('[0-9a-f]{64}',x[k]) for k in ('brief','report')))
        require(x['file'].startswith(key+'_') and Path(x['file']).name==x['file'])
        if old:require(old['choice'] is None and x['choice'] and all(old[k]==x[k] for k in ('brief','file','report')))
        if x['choice']:require(type(x['uid'])==int and datetime.datetime.fromisoformat(x['utc']).tzinfo is not None)
        ds[key,i]=x
    elif kind=='offer':
        require(re.fullmatch('[a-f0-9]{24}',key) and key not in ms)
        require(set(x)=={'sender','recipient','subject','reference'} and [x['sender'],x['recipient']] in ROUTES)
        require(x['subject'] in ('finding','question','evidence','proposal'))
        require(re.fullmatch(r'(REQ|TASK|DEC|TEST|RISK)-[0-9]{4}',x['reference']))
        ms[key]=(x,'QUEUED')
    else:
        require(kind in ('ack','cancel') and ms[key][1]=='QUEUED')
        msg=ms[key][0];require(x==msg['recipient' if kind=='ack' else 'sender'])
        ms[key]=(msg,'ACKNOWLEDGED' if kind=='ack' else 'CANCELLED')
def verify(db):
    require(db.execute('PRAGMA integrity_check').fetchall()==[('ok',)])
    require([r[0] for r in db.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY rowid")]==SCHEMA)
    ds,ms={},{};prev='0'*64
    for expected,(n,body,seal) in enumerate(db.execute('SELECT * FROM events ORDER BY n'),1):
        require(n==expected and digest((prev+body).encode())==seal)
        transition(ds,ms,json.loads(body));prev=seal
    require(sorted((k,i,encode(x),phase(x)) for (k,i),x in ds.items())==db.execute('SELECT * FROM decisions ORDER BY id,rev').fetchall())
    require(sorted((k,encode(x),v) for k,(x,v) in ms.items())==db.execute('SELECT * FROM messages ORDER BY id').fetchall())
    return ds,ms,prev
def append(db,kind,key,x):
    ds,ms,prev=verify(db)
    event=dict(type=kind,id=key,data=x,at=now(),operator=os.getuid())
    transition(ds,ms,event)
    body=encode(event)
    db.execute('INSERT INTO events(body,seal) VALUES(?,?)',(body,digest((prev+body).encode())))
    if kind=='decision':
        db.execute('INSERT OR REPLACE INTO decisions VALUES(?,?,?,?)',(key,x['version'],encode(x),phase(x)))
    else:db.execute('INSERT OR REPLACE INTO messages VALUES(?,?,?)',(key,encode(ms[key][0]),ms[key][1]))
@contextmanager
def transaction(folder,initialize=False):
    require(folder.resolve()==folder)
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    p=folder/DB;marker=folder/'initialized'
    check_path(marker)
    fresh=initialize and not marker.exists() and not p.exists()
    if fresh:
        require(not any(folder.glob(DB+'-*')))
        with marker.open('x') as f:f.write('Walk 2.0.2\n')
    require(marker.read_text()=='Walk 2.0.2\n')
    with closing(connect(p,fresh)) as db:
        db.execute('BEGIN IMMEDIATE')
        if fresh:
            for stmt in SCHEMA:db.execute(stmt)
        verify(db)
        yield db
        verify(db)
        db.commit()
def snapshot(db):
    ds,ms,head=verify(db)
    return dict(decisions=len(ds),messages=len(ms),events=db.execute('SELECT count(*) FROM events').fetchone()[0],head=head)
def backup(folder):
    with transaction(folder) as db:
        expected=snapshot(db)
        p=folder/('backup-'+secrets.token_hex(8)+'.sqlite3')
        with closing(connect(folder/DB)) as src,closing(connect(p,True)) as dest:
            src.backup(dest)
            require(snapshot(dest)==expected)
        manifest=dict(**expected,sha256=digest(p.read_bytes()))
        p.with_suffix('.json').write_text(encode(manifest))
        return p,manifest
def restore(p,target):
    check_path(p);require(target.resolve()==target and not target.exists())
    data=p.read_bytes()
    m=json.loads(p.with_suffix('.json').read_bytes())
    require(digest(data)==m.pop('sha256'))
    target.mkdir(mode=0o700)
    dest=target/DB
    dest.write_bytes(data)
    with closing(connect(dest)) as db:require(snapshot(db)==m)
    (target/'initialized').write_text('Walk 2.0.2\n')
    return m
