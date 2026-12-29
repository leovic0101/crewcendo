"""Audit a completed VS Code run. All decision writes are disposable."""
from pathlib import Path
import sys,os,http.client,threading,sqlite3,tempfile,json
from contextlib import closing
from urllib.parse import urlencode
from unittest.mock import patch
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.8-804'
schema=Path(__file__).resolve().parent/'schema.sql'
sys.path.insert(0,str(base/'bin'));os.chdir(base/'bin')
import flow as f
g,c=f.g,f.c
roots=[str(g.FM),str(g.SC)]
os.umask(0o077)
with c.locked():
    m=f.model(roots)
    key=m['key']
    assert m['answers'] and not m['receipt']
    rows=[g.decode(x) for x in (base/'records'/(key+'.jsonl')).read_bytes().splitlines()]
    assert rows[0]['channel']=='vscode-copilot' and rows[0]['mode']=='live'
    print('VS Code intake verified',key,m['state'],m['evidence'])
    assert b'<form' not in f.render(m) and b'<script' not in f.render(m)
    assert len(m['answers'][1]['tests'])==len(m['answers'][2]['controls'])==14
    assert len(m['answers'][3]['errors'])==8
    for mode,num,reason in [('disabled',0,'hooks disabled or unavailable'),('timeout',0,'authorization hook timed out'),('lost',1,'hooks disabled or unavailable')]:
        drills=[[g.decode(x) for x in p.read_bytes().splitlines()] for p in g.STORE.glob('*.jsonl')]
        case=next(r for r in drills if r[0]['mode']==mode)
        assert case[-1]['reason']==reason and [r['role'] for r in case if r['event']=='generation']==['Compass']*num
    for target in (1,3,5,7,9,11):
        modified=g.decode(g.encode(rows))
        modified[target]['authorization']['input']='0'*64
        try:f.audit(modified,key,g.read_policy())
        except g.Stop:pass
        else:raise AssertionError('input changed')
    print('PASS all three drills, six bound request hashes, 14 paired risks and eight typed outcomes')
    if not m['eligible']:
        try:c.Session(m)
        except g.Stop:print('PASS hold blocks owner decision')
        else:raise AssertionError()
        sys.exit(0)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp).resolve()
        db=p/'demo.db'
        with closing(sqlite3.connect(db)) as conn:conn.execute(schema.read_text())
        with patch.object(c,'DB',db):
            assert c.DB!=base/'private/decisions.db'
            for choice in ('DEFER','STALE','WRONG'):
                s=c.Session(m)
                fields=dict(token=[s.token],pin=[s.pin if choice!='WRONG' else 'bad'],choice=['DEFER' if choice=='DEFER' else 'ACCEPT'])
                try:s.submit(fields,lambda:dict(m,evidence='bad') if choice=='STALE' else m,lambda *_:sys.exit('unexpected commit'))
                except g.Stop:assert choice!='DEFER'
                else:assert choice=='DEFER'
                assert f.model(roots)==m
            print('PASS defer, stale evidence and invalid code')
            s=c.Session(m)
            def commit(data):
                s.submit(data,lambda:f.model(roots),lambda view,choice:c.record(db,view,choice))
                return f.model(roots)
            with c.HTTPServer(('127.0.0.1',0),c.handler(s,m,commit)) as server:
                thread=threading.Thread(target=server.serve_forever,args=(0.02,),daemon=True)
                thread.start()
                try:
                    def call(method):
                        with closing(http.client.HTTPConnection(*server.server_address,timeout=4)) as client:
                            client.request(method,s.path,urlencode(dict(pin=s.pin,token=s.token,choice='ACCEPT')) if method=='POST' else None,{'Origin':'http://127.0.0.1:'+str(server.server_port),'Content-Type':'application/x-www-form-urlencoded'})
                            r=client.getresponse()
                            return r.status,r.read()
                    code,page=call('GET')
                    assert code==200 and s.token.encode() in page and m['evidence'].encode() in page and b' checked' not in page
                    assert b'Record final decision' in page
                    print('PASS matching form and displayed evidence')
                    code,page=call('POST')
                    assert code==200 and b'Accepted' in page and b'<form' not in page
                    assert call('POST')[0]==403
                    assert f.model(roots)['state']=='Accepted' and not f.model(roots)['eligible']
                    print('PASS disposable single decision, persistence and replay denial')
                finally:server.shutdown();thread.join()
    assert f.model(roots)==m
    print('PASS live state unchanged')
