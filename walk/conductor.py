"""Walk 2.0.1 • portable decision review. Trusted local owner only."""
import argparse,base64,datetime,hashlib,html,json,os,re,sys,time,tempfile,fcntl
from pathlib import Path
from urllib.parse import urlsplit
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import ledger as L,sqlite3
ROOT=HERE.parent
OUT=ROOT/'docs'/'decisions'
STATE=ROOT/'.walk'
def need(ok):
    if not ok: raise ValueError('Invalid, incomplete or changed evidence. Check the brief, report and revision.')
def sha(b):return hashlib.sha256(b).hexdigest()
def e(s):return html.escape(str(s))
def render(d):
    def valid(x):
        need(type(x)==str and x.strip() and x.isprintable() and len(x)<5000)
    keys='id date slug project owner title summary recommend why scope revisit unknown cost'.split()
    for k in keys:valid(d[k])
    datetime.date.fromisoformat(d['date'])
    need(re.fullmatch('DEC-[0-9]{4}',d['id']) and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',d['slug']) and type(d['revision'])==int and 1<=d['revision']<=99)
    opts=d['options']; sources=d['sources'];sc=d['scenarios']
    need(2<=len(opts)<=5 and len(sources)>=2 and len(sc)>=2 and len(d['risks'])>=2 and len(opts)==len(d['hours']))
    for key,size in [('options',6),('sources',3),('risks',5)]:
        need(type(d[key])==list)
        for row in d[key]:
            need(type(row)==list and len(row)==size)
            for item in row:valid(item)
    for name,steps,result in sc:
        need(type(steps)==list and len(steps)==4)
        for item in [name,result]+steps:valid(item)
    labels=[o[0] for o in opts]
    need(labels==list('ABCDE'[:len(opts)]) and d['recommend'] in labels)
    def refs(s):
        ids=s.split(',')
        need(all(i.isdecimal() and 1<=int(i)<=len(sources) for i in ids))
        return ' '.join(f'<a href="#s{i}">[{i}]</a>' for i in ids)
    src=''
    for i,(name,fact,url) in enumerate(sources,1):
        link=e(name)
        if url!='local':
            u=urlsplit(url);need(u.scheme=='https' and u.hostname and not u.username and not u.password)
            link=f'<a rel="noopener noreferrer" target="_blank" href="{e(url)}">{link} ↗</a>'
        src+=f'<li id="s{i}"><strong>{link}</strong><br>{e(fact)}</li>'
    options=model=''
    for (letter,name,fit,effort,reason,cite),(a,b) in zip(opts,d['hours']):
        need(all(type(n) in (int,float) and 0<=n<=10000 for n in (a,b)))
        pick=letter==d['recommend']
        options+=f"""<article class="{'pick' if pick else ''}"><b>{letter} {'· Recommended' if pick else ''}</b><h3>{e(name)}</h3><strong>{e(fit)}</strong><p>{e(reason)}</p><small>{e(effort)} {refs(cite)}</small></article>"""
        model+=f'<article><h3>{letter} · {e(name)}</h3><label>Setup<br><input type="number" min="0" max="10000" step="any" value="{a}"></label><label>Monthly<br><input type="number" min="0" max="10000" step="any" value="{b}"></label><i class="bar"></i><output>{a+36*b} h</output></article>'
    script=(HERE/'view.js').read_text().replace('SCENES',json.dumps(sc).replace('<',r'\u003c'))
    fields={k.upper():e(d[k]) for k in keys}
    fields.update(REF=f"{d['id']} · {d['date']} · v{d['revision']:02}",PICK=d['recommend'],NAME=e(opts[labels.index(d['recommend'])][1]),OPTIONS=options,MODEL=model,SOURCES=src,
      RISKS=''.join(f'<details open><summary>{e(level)} · {e(title)} {refs(ref)}</summary><p>{e(action)}</p><strong>Remaining risk</strong> {e(left)}</details>' for level,title,action,left,ref in d['risks']),
      BUTTONS=''.join(f'<button data-scene="{i}" aria-pressed="{str(i==0).lower()}">{e(s[0])}</button>' for i,s in enumerate(sc)),
      STEPS=''.join(f'<div class="step"><b>0{i+1}</b><br><span>{e(s)}</span></div>' for i,s in enumerate(sc[0][1])),
      OUTCOME=e(sc[0][2]),STATIC=''.join(f'<p><strong>{e(name)}</strong><br>{e(" → ".join(steps))}<br>{e(result)}</p>' for name,steps,result in sc),
      SCRIPT=script,HASH=base64.b64encode(hashlib.sha256(script.encode()).digest()).decode())
    return re.sub('@([A-Z]+)@',lambda m:fields[m[1]],(HERE/'report.html').read_text()).encode()
def save(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data); f.flush();os.fsync(f.fileno())
    os.replace(f.name,path)
def run(source,cmd,choice=None):
    raw=source.read_bytes();d=json.loads(raw);page=render(d)
    key=d['id'];v=d['revision']
    name=f"{key}_{d['date']}_{d['slug']}_v{v:02}.html"
    report=OUT/name
    for folder in (OUT,STATE):
        need(folder.resolve()==folder);folder.mkdir(parents=True,exist_ok=True)
    need(not report.is_symlink())
    with L.transaction(STATE,cmd=='prepare' and not any(STATE.glob('DEC-*.json'))) as db:
        history=[json.loads(row[0]) for row in db.execute('SELECT entry FROM decisions WHERE id=? ORDER BY rev',(key,))]
        fingerprint=dict(version=v,brief=sha(raw),report=sha(page),file=name)
        if cmd=='prepare' and v==len(history)+1:
            need(not report.exists() or report.read_bytes()==page)
            if not report.exists():save(report,page)
            history.append(dict(**fingerprint,choice=None))
            L.append(db,'decision',key,history[-1])
        need(v==len(history) and history and all(history[-1][k]==val for k,val in fingerprint.items()) and report.read_bytes()==page and source.read_bytes()==raw)
        last=history[-1]
        if choice is not None:
            need(not last['choice'] and choice in [o[0] for o in d['options']]+['DECLINE'])
            last.update(choice=choice,utc=L.now(),uid=os.getuid())
            L.append(db,'decision',key,last)
        return report,last

def migrate():
    # Import only the single, verified DEC-0001 legacy record. Never infer a choice.
    src=STATE/'DEC-0001.json'
    L.check_path(src)
    need(sorted(STATE.glob('DEC-*.json'))==[src])
    with (STATE/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        old=src.read_bytes()
        need(sha(old)=='d344c41684c604775d164df268feddc90e4e73d6e5087d77a80c1489587a707e')
        item,=json.loads(old)
        data=(HERE/'brief.json').read_bytes();page=render(json.loads(data))
        need(item['choice']=='B' and sha(data)==item['brief'] and sha(page)==item['report'] and (OUT/item['file']).read_bytes()==page)
        with L.transaction(STATE,True) as db:
            ds,_,_=L.verify(db)
            if not ds:L.append(db,'decision','DEC-0001',item)
            else:need(ds.get(('DEC-0001',1))==item)
            need(src.read_bytes()==old)
            return L.snapshot(db)

def operate(args):
    cmd,*parts=args
    if cmd=='migrate' and not parts:return migrate()
    if cmd=='backup' and not parts:
        p,m=L.backup(STATE);return dict(path=str(p),**m)
    if cmd=='restore' and len(parts)==2:
        return L.restore(Path(parts[0]).absolute(),Path(parts[1]).absolute())
    with L.transaction(STATE) as db:
        if cmd=='integrity' and not parts:return L.snapshot(db)
        if cmd=='inbox' and len(parts)==1:
            need(parts[0] in {r[1] for r in L.ROUTES})
            return [dict(id=k,**x) for k,(x,v) in L.verify(db)[1].items() if x['recipient']==parts[0] and v=='QUEUED']
        if cmd=='offer' and len(parts)==4:
            key=L.secrets.token_hex(12)
            L.append(db,cmd,key,dict(zip(('sender','recipient','subject','reference'),parts)))
        elif cmd in ('ack','cancel') and len(parts)==2:
            key=parts[0];L.append(db,cmd,key,parts[1])
        else:need(False)
        return dict(id=key,state=L.verify(db)[1][key][1])

def main():
    os.umask(0o077)
    if sys.argv[1:2] and sys.argv[1] in "migrate backup restore integrity offer inbox ack cancel".split():
        print(json.dumps(operate(sys.argv[1:]),indent=2));return
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['prepare','review','status'])
    parser.add_argument('brief',type=Path,nargs='?',default=HERE/'brief.json')
    a=parser.parse_args()
    p,state=run(a.brief,a.action)
    print(p.as_uri(),json.dumps(state,indent=2),sep='\n')
    if a.action!='review' or state['choice']:return
    need(all(s.isatty() for s in [sys.stdin,sys.stdout,sys.stderr]))
    current=a.brief.read_bytes();need(sha(current)==state['brief'])
    d=json.loads(current)
    print('Read the report above before choosing.',d['title'],d['scope'],sep='\n')
    for opt in d['options']:print(opt[0],opt[1])
    start=time.monotonic()
    ans=input('Enter option letter or DECLINE. Return pauses. Expires in 15 minutes. ').strip()
    if ans:
        need(time.monotonic()-start<900 and a.brief.read_bytes()==current)
        print(run(a.brief,'review',ans)[1])
if __name__=='__main__':
    try:main()
    except (sqlite3.Error,OSError,ValueError,TypeError,KeyError,IndexError,EOFError,KeyboardInterrupt) as err:
        sys.exit('Stopped. No authorization granted. '+str(err))
