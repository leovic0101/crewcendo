"""Run from the installed bin with /usr/bin/python3 -I -B. No real decisions."""
import sys,http.client,threading,sqlite3,tempfile,shutil,os
from pathlib import Path
from contextlib import closing
from urllib.parse import urlencode
from unittest.mock import patch
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-728'
assert Path.cwd()==base/'bin'
sys.path.insert(0,str(base/'bin'))
import flow as f
g,c=f.g,f.c
roots=[str(g.FM),str(g.SC)]
os.umask(0o077)
with c.locked():
    m=f.model(roots)
    assert m['eligible'] and m['info'] and not m['receipt']
    key=m['key']
    rows=[g.decode(x) for x in (base/'records'/(key+'.jsonl')).read_bytes().splitlines()]
    assert rows[0]['channel']=='vscode-copilot' and sum(x['event']=='intake' for x in rows)==1
    print('VS Code intake verified',key,m['evidence'])
    assert b'<form' not in f.render(m) and b'<script' not in f.render(m)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp).resolve()
        db=p/'demo.db'
        with closing(sqlite3.connect(db)) as conn:conn.execute((base/'tools/schema.sql').read_text())
        folder=p/'packages'/key
        shutil.copytree(base/'packages'/key,folder)
        saved=folder/'plan.md'
        saved.write_bytes(saved.read_bytes()+b'drift')
        try:c.package(p,key,rows[-1])
        except g.Stop:print('PASS changed package blocked')
        else:raise AssertionError()
        with patch.object(c,'DB',db):
            assert c.DB!=base/'private/decisions.db'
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
                    assert code==200 and b'Recorded ACCEPT' in page and b'<form' not in page
                    assert call('POST')[0]==403
                    assert f.model(roots)['state']=='Accepted' and not f.model(roots)['eligible']
                    print('PASS disposable single decision, persistence and replay denial')
                finally:server.shutdown();thread.join()
    assert f.model(roots)==m
    print('PASS live state unchanged')
