import sys,os,tempfile,sqlite3,io,json,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_design import *
def trial():
    os.umask(0o077)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp).resolve()
        for k in ['private','packages','reports','records']:(root/k).mkdir()
        db=root/'private/decisions.db'
        with sqlite3.connect(db) as conn:conn.execute((Path(__file__).resolve().parent/'schema.sql').read_text())
        captured=[]
        def mock(ctl,body):
            ctl.consume(body)
            ctl.sent()
            return dict(message=dict(content=json.dumps(sample(body['format']))))
        check=g.preflight
        def preflight(r):
            with patch.object(g,'BASE',base),patch.object(g,'STORE',base/'records'):return check(r)
        with patch.object(g,'BASE',root),patch.object(g,'STORE',root/'records'),patch.object(c,'DB',db),patch.object(c,'REPORTS',root/'reports'),patch.object(g,'preflight',preflight),patch.object(b,'available',return_value=True),patch.object(b,'status',side_effect=captured.append),patch.object(b.Controller,'request',mock),patch.object(i,'parse',return_value='copilot/rehearsal'),patch.object(sys,'stdin',io.TextIOWrapper(io.BytesIO(b'\n'))):
            i.chat(roots,'live')
            m=f.model(roots)
            assert m['eligible'],captured
            i.chat(roots,'live')
            assert m==f.model(roots) and captured[-1]['route']=='No calls'
            name=root/'packages'/m['key']/'review.json'
            name.chmod(0o600);name.write_bytes(b'drift');name.chmod(0o400)
            try:f.model(roots)
            except g.Stop:pass
            else:raise AssertionError('changed package')
            print('PASS mock workflow, protected pending review, changed package denied')
if __name__=='__main__':trial()
