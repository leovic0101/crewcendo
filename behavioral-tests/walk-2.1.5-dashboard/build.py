import os,sys,hashlib,json,copy,stat,tempfile,sqlite3
from pathlib import Path
here=Path(__file__).resolve().parent
home=Path.home()/'Documents/Codex'
old=home/'Walk-Local-2.1.4.12'
base=home/'Walk-Local-2.1.5'
ws=Path('/Volumes/dev/development/forgemind/ForgeMind.code-workspace')
def need(v):
    if not v:raise ValueError('unexpected input or release drift')
def sha(b):return hashlib.sha256(b).hexdigest()
def encode(data):return (json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()
def create():
    raw=(here/'before.json').read_bytes()
    need(sha(raw)=='3638f9ff0ff1fffb306cd5156b9dab3cb7c8476085b778bf783d18a5d840a98c')
    obj=json.loads(raw.replace(str(old).encode(),str(base).encode()))
    jobs=obj['tasks']['tasks']
    for op,title in [('validate','Validate and refresh'),('snapshot','Open dashboard'),('operator','Final decision (operator only)'),('test','Test dashboard in isolation')]:
        j=copy.deepcopy(jobs[0])
        j['label']='Walk 2.1.5 - '+title
        j['args'][2:4]=[str(base/'bin/center.py'),op]
        jobs.append(j)
    new=encode(obj)
    f={}
    raw=(old/'bin/files.json').read_bytes()
    need(sha(raw)=='4ef6e9040d18d391c7fa5b992d38b978008476b50a3c75a608d6f8497102376d')
    for k,h in json.loads(raw).items():
        f[k]=(old/'bin'/k).read_bytes()
        need(sha(f[k])==h)
    pins=json.loads(f['inputs.json'])
    pins[str(ws)]=sha(new)
    for k,h in pins.items():
        if k!=str(ws):need(Path(k).resolve()==Path(k) and sha(Path(k).read_bytes())==h)
    code=f['guard.py'].decode().replace(old.name,base.name).replace("'source.py']","'source.py','center.py','test_center.py','history.json','page.html']").replace(sha(f['inputs.json']),sha(encode(pins)))
    f['guard.py']=code.encode()
    f['inputs.json']=encode(pins)
    f['planner.py']=f['planner.py'].replace(b'roots=[b for b in (g.BASE,',b"roots=[b for b in (g.BASE,g.BASE.parent/'Walk-Local-2.1.4.12',")
    for name in ('center.py','test_center.py','history.json','page.html'):f[name]=(here/name).read_bytes()
    f['files.json']=encode({k:sha(b) for k,b in f.items()})
    return f,new
def main(op):
    os.umask(0o077)
    files,new=create()
    if op=='install':
        base.mkdir(mode=0o700)
        for d in ['bin','records','packages','evidence','private','reports','tools']:(base/d).mkdir(mode=0o700)
        for k,b in files.items():
            p=base/'bin'/k
            with p.open('xb') as fp:fp.write(b)
            p.chmod(0o400)
        for p in (old/'evidence').iterdir():
            dest=base/'evidence'/p.name
            with dest.open('xb') as out:out.write(p.read_bytes())
            dest.chmod(0o400)
        db=sqlite3.connect(base/'private/decisions.db')
        db.execute((here/'schema.sql').read_text())
        db.commit()
        db.close()
    for k,b in files.items():
        p=base/'bin'/k
        need(p.resolve()==p and p.read_bytes()==b and stat.S_IMODE(p.stat().st_mode)==0o400)
    if op in ('enable','rollback'):
        a,b=(here/'before.json').read_bytes(),new
        if op=='rollback':a,b=b,a
        need(ws.resolve()==ws and ws.stat().st_nlink==1 and ws.read_bytes()==a)
        with tempfile.NamedTemporaryFile(dir=ws.parent,delete=False) as fp:fp.write(b)
        tmp=Path(fp.name)
        tmp.chmod(stat.S_IMODE(ws.stat().st_mode))
        need(tmp.read_bytes()==b and ws.read_bytes()==a)
        os.replace(tmp,ws)
        need(ws.read_bytes()==b)
    elif op=='verify':need(ws.read_bytes()==new)
    else:need(op=='install')
    print(op,base,sha(files['files.json']))
if __name__=='__main__':main(sys.argv[1])
