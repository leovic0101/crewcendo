"""Positive and negative decision controls for a synthetic draft and disposable ledger only."""
import sys,os,tempfile,sqlite3,http.client,threading
from urllib.parse import urlencode
from pathlib import Path
from contextlib import closing
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_design import c,g,f
os.umask(0o077)
with tempfile.TemporaryDirectory() as tmp:
    db=Path(tmp).resolve()/'demo.db'
    with closing(sqlite3.connect(db)) as conn:conn.execute((Path(__file__).resolve().parent/'schema.sql').read_text())
    m=dict(eligible=True,state='Ready for review',evidence='f'*64,release='test',last=dict(key='test'),key='test',time='test',provider='fixture',detail='Synthetic',history=[],receipt=None,answers=[{},dict(independentConcern='test'),dict(concern='test'),{},{},{}],docs={'m0-adr-proposals.md':'test','m0-interfaces.md':'test','m0-threat-model.md':'test'})
    def view():
        with closing(c.connect(db)) as conn:receipt=c.decision(conn,'test')
        return dict(m,eligible=not receipt,state='Accepted' if receipt else m['state'],receipt=receipt)
    def save(item,choice):c.record(db,item,choice)
    for choice in ('DEFER','STALE','INVALID','ACCEPT'):
        session=c.Session(view())
        def commit(data):
            session.submit(data,lambda:dict(m,evidence='stale') if choice=='STALE' else view(),save)
            return view()
        with c.HTTPServer(('127.0.0.1',0),c.handler(session,m,commit)) as server:
            th=threading.Thread(target=server.serve_forever,args=(0.03,),daemon=True)
            th.start()
            try:
                def post():
                    with closing(http.client.HTTPConnection(*server.server_address,timeout=3)) as client:
                        client.request('POST',session.path,urlencode(dict(pin='bad' if choice=='INVALID' else session.pin,token=session.token,choice='DEFER' if choice=='DEFER' else 'ACCEPT')),{'Origin':'http://127.0.0.1:'+str(server.server_port),'Content-Type':'application/x-www-form-urlencoded'})
                        response=client.getresponse()
                        return response.status,response.read()
                status,body=post()
                assert status==(409 if choice in ['INVALID','STALE'] else 200)
                assert post()[0]==403
                assert bool(view()['receipt'])==(choice=='ACCEPT')
                if choice=='ACCEPT':assert b'Accepted' in body and b'<form' not in body
            finally:server.shutdown();th.join()
    try:c.record(db,m,'DECLINE')
    except g.Stop:pass
    else:raise AssertionError('duplicate approval')
    print('PASS synthetic loopback · defer, stale, wrong code, accept, replay, duplicate')
