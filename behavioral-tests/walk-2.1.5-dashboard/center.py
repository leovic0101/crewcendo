"""ForgeMind 2.1.5 · read-only reports and short-lived operator session."""
import os,sys,sqlite3,time,secrets,datetime,html,json,re,stat,tempfile,fcntl
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import parse_qs
from contextlib import closing,contextmanager
sys.path.insert(0,str(Path(__file__).resolve().parent))
import guard as g, source as src
need=g.need
BASE=g.BASE
DB=BASE/'private/decisions.db'
REPORTS=BASE/'reports'
OPS={'ask':'Compass advice','verify':'Guard verification','package':'Spec Kit planning','inspect':'Draft verification','review':'Source replay','discover':'Source investigation','validate':'Release validation'}
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def digest(o):return g.sha(g.encode(o))
def release():return g.sha(g.regular(g.BIN/'files.json',True))
@contextmanager
def locked():
    g.protected(g.STORE)
    fd=os.open(g.STORE,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        yield
    finally:os.close(fd)
def package(directory,key,end):
    path=directory/'packages'/key
    g.protected(path)
    need(set(end['files'])=={p.name for p in path.iterdir()},'package contents')
    result={}
    for name,h in end['files'].items():
        need(re.fullmatch('[a-z]+[.](md|html|json)',name),'package path')
        raw=g.regular(path/name)
        need(g.sha(raw)==h,'package changed')
        if name.endswith('.json'):result[name]=g.decode(raw)
    return result
def qualify(rows,doc):
    es=[r['event'] for r in rows]
    need(es==['started']+['negative-control']*6+['positive-control']+['false-consensus']*2+['classification-control']*4+['testReplay','replay','generation','response','package'],'incomplete gate')
    need(len({r['case'] for r in rows[1:7]})==6 and all(r['retry']=='BLOCKED' and not r['workerCalls'] and not r['modelCalls'] for r in rows[1:7]),'guard failures')
    need(rows[7]['simulatedCalls']==['Compass','Probe','Forge','Compass'] and rows[7]['modelCalls']==0,'routing')
    need(all(x['preserved'] for x in rows[8:10]) and {x['expected'] for x in rows[10:14]}=={'GAP','UNCERTAIN','DISAGREEMENT','REPEATED'} and all([a['kind'] for a in x['actual']]==[x['expected']] for x in rows[10:14]),'comparison controls')
    need('Ran 4 tests' in rows[-5]['output'] and rows[-5]['output'].endswith('\nOK\n'),'regressions')
    need(rows[-3]['role']==rows[-2]['role']=='Sentinel' and rows[-3]['tools']==[] and rows[-2]['reply']==doc['verdict'],'reviewer identity')
    need(doc['human']=='PENDING' and rows[-1]['humanDecision']=='PENDING' and doc['evidence']==rows[-4]['inputs']==src.HASHES and doc['checks']==rows[-4]['checks'],'mismatched evidence')
    t=doc['checks']['independent']
    need(len(t)==64,'partial scenarios')
    for ix,label in [(0,'original'),(32,'candidate')]:
        c=t[ix]
        need(c['version']==label and c['passed'] is True and c['expected']==c['observed']=='31 valid scenarios','control failed')
        for index,row in enumerate(t[ix+1:ix+32],1):
            key='AT-%02d'%index
            need(row['version']==label and row['input']==key+' deliberately inconsistent' and row['expected']==key+': spec and guide texts differ' and row['passed']==bool(ix) and row['observed']==(row['expected'] if ix else 'no error'),'scenario mismatch')
    return doc['hold'] is False and not src.withhold(doc['verdict'])
def load_run(directory,key,expected=None):
    need(re.fullmatch('[a-f0-9]{32}',key),'run identifier')
    raw=g.regular(directory/'records'/(key+'.jsonl'))
    need(expected is None or expected==g.sha(raw),'historical evidence changed')
    rows=[g.decode(x) for x in raw.splitlines()]
    start,end=rows[0],rows[-1]
    need(start['event']=='started' and start['action'] in OPS,'unknown run')
    act=start['action']
    if not expected:need(start['release']==release(),'wrong build')
    stamp=datetime.datetime.fromisoformat(start['time']).astimezone(datetime.timezone.utc).isoformat()
    item=dict(key=key,version=directory.name.split('Local-')[-1],action=act,stamp=stamp,hash=g.sha(raw),roles=[x['role'] for x in rows if x['event']=='generation'],status='Stopped',notes={},count=len(rows))
    if end['event']=='package':
        data=package(directory,key,end)
        item['status']='Draft'
        if act in ('review','validate'):
            doc=data['review.json']
            item['notes']=doc['verdict']
            item['status']='Hold' if doc['hold'] else 'Reviewed'
            if act=='validate':
                item['status']='Ready' if qualify(rows,doc) else 'Hold'
        if act=='inspect':item['status']='Matched' if data['verification.json']['status']=='TRACE_MATCH' else 'Hold'
    elif end['event']=='classification-control':item['status']='Checked'
    elif end['event']=='review':item['status']='Advisory'
    return item
def history():
    old=g.decode(g.regular(g.BIN/'history.json',True))
    items=[load_run(BASE.parent/('Walk-Local-'+x['version']),x['run'],x['digest']) for x in old]
    for p in g.STORE.iterdir():
        need(p.suffix=='.jsonl','unexpected record')
        items.append(load_run(BASE,p.stem))
    return sorted(items,key=lambda i:(i['stamp'],i['key']),reverse=True)
def connect(path):
    g.protected(path.parent)
    st=path.lstat()
    need(path.resolve()==path and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o600,'private ledger')
    db=sqlite3.connect(path.as_uri()+'?mode=rw',uri=True,timeout=3,isolation_level=None)
    db.execute('pragma trusted_schema=OFF')
    need(db.execute('pragma quick_check').fetchall()==[('ok',)],'ledger integrity')
    return db
def decision(db,r):
    row=db.execute('SELECT * FROM decisions WHERE release=?',(r,)).fetchone()
    if row:need(row[-1]==digest(row[:-1]) and row[3] in ('ACCEPT','DECLINE'),'invalid receipt')
    return row
def summary(items,r,receipt):
    current=[i for i in items if i['version']=='2.1.5' and i['action'] in ('review','validate','discover','verify')]
    last=next((i for i in current if i['action']=='validate'),None)
    ready=bool(last and last['status']=='Ready')
    if last:
        for row in current:
            if row==last:break
            if row['status'] in ('Stopped','Hold','Draft'):ready=False
    identity=digest([r,last['key'],last['hash']]) if last else ''
    state='Ready for review' if ready else 'Review blocked' if current else 'Validation needed'
    if receipt:
        state=('Accepted' if receipt[3]=='ACCEPT' else 'Declined') if identity==receipt[1] and ready else 'Historical decision'
    return dict(items=items,release=r,last=last,evidence=identity,state=state,receipt=receipt,eligible=ready and not receipt)
def model(roots):
    g.preflight(roots)
    g.protected(BASE/'evidence')
    for k,h in src.HASHES.items():need(g.sha(g.regular(BASE/'evidence'/k,True))==h,'evidence drift')
    g.protected(BASE/'packages')
    items=history()
    with closing(connect(DB)) as db:return summary(items,release(),decision(db,release()))
def record(path,m,choice):
    need(m['eligible'] and choice in ('ACCEPT','DECLINE'),'decision not available')
    fields=(m['release'],m['evidence'],m['last']['key'],choice,now(),os.getuid())
    with closing(connect(path)) as db:
        db.execute('BEGIN IMMEDIATE')
        need(not decision(db,m['release']),'already decided')
        db.execute('insert into decisions values(?,?,?,?,?,?,?)',fields+(digest(fields),))
        db.commit()
def esc(s):return html.escape(str(s),quote=True)
def report_name(m):return 'DEC-0007_walk-215_'+(m['evidence'] or 'pending')[:12]+'_'+m['state'].replace(' ','-')+'.html'
def render(m,form='',brief=False):
    page=g.regular(g.BIN/'page.html',True).decode()
    last=m['last']
    def row(i):
        roles=' → '.join(i['roles']) or 'Local checks'
        when=i['stamp'][:16].replace('T',' ')
        extra=''.join('<p><b>'+esc(k)+'</b> · '+esc(v)+'</p>' for k,v in i['notes'].items())
        return f"""<details><summary><time>{esc(when)}</time><b>{esc(OPS[i['action']])}</b><span>{esc(i['version'])}</span><em>{esc(i['status'])}</em></summary><p>{esc(roles)} · {i['count']} events</p><code>{esc(i['key'])}<br>{esc(i['hash'])}</code>{extra}</details>"""
    notes=''.join('<p><b>'+k.title()+'</b> · '+esc(last['notes'][k])+'</p>' for k in ('correctness','architecture','coverage') if last and k in last['notes'])
    proof=last and last['status'] in ('Hold','Ready')
    values=dict(title='Decision brief' if brief else 'ForgeMind',state=esc(m['state']),time=esc(now()),release=esc(m['release']),identity=esc(m['evidence'] or 'Awaiting verification'),run=esc(last['key'] if last else 'No release run'),notes=notes or 'A complete review has yet to be recorded.',count=str(len(m['items'])),history=''.join(map(row,m['items'])),controls='6 / 6' if proof else '—',cases='31 / 31' if proof else '—',tests='4 / 4' if proof else '—',form=form,receipt=esc('Recorded '+m['receipt'][3]+' · '+m['receipt'][4]+' · evidence '+m['receipt'][1] if m['receipt'] else 'No decision recorded for this release.'),guidance='Review the evidence and decide whether to retain this supervised local build.' if m['eligible'] else 'Run Validate and refresh to collect evidence.' if not last else 'Keep the current disposition. Resolve any hold or stale evidence before further use.' if not m['eligible'] else '',mode='Operator session' if form else 'Read-only snapshot')
    values['brief']='' if brief or form else '<a href="'+esc(report_name(m))+'">Decision brief ↗</a>'
    return re.sub(r'@@(\w+)@@',lambda x:values[x[1]],page).encode()
def snapshot(m):
    g.protected(REPORTS)
    for name,brief in [('Dashboard.html',False),(report_name(m),True)]:
        with tempfile.NamedTemporaryFile(dir=REPORTS,delete=False) as out:out.write(render(m,brief=brief))
        os.replace(out.name,REPORTS/name)
    print('Dashboard',REPORTS/'Dashboard.html',flush=True)
    print('Decision brief',REPORTS/name,flush=True)
    print(m['state'],len(m['items']),'runs',flush=True)
class Session:
    def __init__(self,m):
        need(m['eligible'],'no eligible candidate')
        self.evidence=m['evidence']
        self.path='/'+secrets.token_urlsafe(26)
        self.pin=secrets.token_hex(4)
        self.token=secrets.token_hex(24)
        self.limit=time.monotonic()+900
        self.used=False
    def form(self):
        return f"""<form method="post" autocomplete="off"><input type="hidden" name="token" value="{self.token}"><label>Enter the one-time code from your VS Code terminal <input type="password" maxlength="8" name="pin" required></label><p><label><input type="radio" name="choice" required value="ACCEPT"> Accept this build</label> <label><input type="radio" name="choice" required value="DECLINE"> Decline this build</label></p><p><button type="submit">Record final decision</button></p></form><form method="post"><input type="hidden" name="token" value="{self.token}"><input type="hidden" name="pin" value=""><button name="choice" value="DEFER">Defer</button></p></form>"""
    def submit(self,data,get,save):
        need(not self.used and time.monotonic()<self.limit,'closed session')
        self.used=True
        need(set(data)=={'token','pin','choice'} and all(len(x)==1 for x in data.values()),'fields')
        need(secrets.compare_digest(data['token'][0],self.token),'invalid form')
        choice=data['choice'][0]
        if choice=='DEFER':return
        need(choice in ('ACCEPT','DECLINE') and secrets.compare_digest(data['pin'][0],self.pin),'invalid decision')
        current=get()
        need(current['eligible'] and self.evidence==current['evidence'] and time.monotonic()<self.limit,'stale evidence')
        save(current,choice)
def handler(session,m,commit):
    class Local(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def setup(self):
            super().setup()
            self.connection.settimeout(4)
        def respond(self,status,body):
            self.send_response(status)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.send_header('Cache-Control','no-store')
            self.send_header('Referrer-Policy','origin')
            self.send_header('Content-Length',str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def valid(self,post=False):
            host='127.0.0.1:'+str(self.server.server_port)
            return (self.path==session.path and self.headers.get_all('Host')==[host] and not session.used and time.monotonic()<session.limit and
                (not post or self.headers.get_all('Origin')==['http://'+host] and self.headers.get_content_type()=='application/x-www-form-urlencoded' and not self.headers.get('Transfer-Encoding')))
        def do_GET(self):
            if not self.valid():return self.respond(403,b'Unavailable')
            self.respond(200,render(m,session.form()))
        def do_POST(self):
            if not self.valid(True):return self.respond(403,b'Unavailable')
            try:
                need(len(self.headers.get_all('Content-Length',[]))==1,'ambiguous length')
                size=int(self.headers['Content-Length'])
                need(0<size<1024,'invalid length')
                data=parse_qs(self.rfile.read(size).decode('ascii'),strict_parsing=True,keep_blank_values=True,max_num_fields=3)
                view=commit(data)
            except Exception:
                return self.respond(409,b'Stopped. Reopen the dashboard and check the recorded status.')
            self.respond(200,render(view))
    return Local
def operator(roots,m):
    need(sys.stdin.isatty() and sys.stdout.isatty(),'interactive operator terminal required')
    session=Session(m)
    def commit(data):
        with locked():
            session.submit(data,lambda:model(roots),lambda view,choice:record(DB,view,choice))
            result=model(roots)
            snapshot(result)
            return result
    with HTTPServer(('127.0.0.1',0),handler(session,m,commit)) as server:
        server.timeout=1
        print('Open the private link on this Mac. Expires in 15 minutes. Ctrl+C cancels.')
        print('http://127.0.0.1:'+str(server.server_port)+session.path)
        print('One-time operator code',session.pin,flush=True)
        while not session.used and time.monotonic()<session.limit:server.handle_request()
def validate(roots):
    log=g.Journal()
    try:
        log.note('started',action='validate',release=release(),terminal=os.getenv('TERM_PROGRAM')=='vscode')
        g.verify_guard(roots,log)
        src.review(g.Local(roots,log),log)
    except BaseException:
        log.note('blocked',status='BLOCKED')
        raise
    finally:log.close()
def main():
    os.umask(0o077)
    need(len(sys.argv)==4 and sys.argv[1] in ('validate','snapshot','operator','test'),'command')
    op=sys.argv[1];roots=sys.argv[2:]
    with locked():
        g.preflight(roots)
        if op=='test':
            import test_center,unittest
            result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_center))
            need(result.wasSuccessful(),'dashboard tests failed')
            print('Disposable rehearsal complete. No operator decision.',flush=True)
            return
        if op=='validate':
            with closing(connect(DB)) as db:need(not decision(db,release()),'release closed. Open dashboard to view the decision')
            try:validate(roots)
            finally:
                view=model(roots)
                snapshot(view)
            need(view['last'] and view['last']['status']=='Ready','validation held')
            return
        m=model(roots)
        snapshot(m)
    if op=='operator':operator(roots,m)
    if op=='snapshot':
        import subprocess
        subprocess.run(['/usr/bin/open',str(REPORTS/'Dashboard.html')],check=True)
if __name__=='__main__':
    try:main()
    except (Exception,KeyboardInterrupt) as exc:
        print('Stopped /',str(exc) if isinstance(exc,g.Stop) else type(exc).__name__,file=sys.stderr)
        sys.exit(1)
