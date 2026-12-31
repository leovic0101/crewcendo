import sys,os,tempfile,shutil,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import setup2113 as setup
sys.path.insert(1,str(setup.S/'task-map'))
import controller as c
assert __debug__
for bad in [['Compass','Forge'],['Compass','Probe','Compass','Probe'],['Compass','Sentinel'],['Compass','Unknown']]:assert not c.permit.valid(bad)
with tempfile.TemporaryDirectory() as td:
 root=Path(td).resolve()
 (root/'pilot/bin').mkdir(parents=True)
 (root/'pilot/private').mkdir(mode=0o700)
 shutil.copy(setup.HERE/'permit.py',root/'pilot/bin')
 (root/'pilot/bin/inputs.json').write_text(json.dumps({str(setup.HERE/'initial-tasks.md'):setup.sha((setup.HERE/'initial-tasks.md').read_bytes())}))
 c.B=root/'pilot/bin';c.STATE=c.B.parent/'private'
 c.TASK='T001'
 assert c.inputs()
 mock=root/'PromptQuest';c.D=mock/'specs/001-flight';c.D.mkdir(parents=True)
 shutil.copy(setup.HERE/'initial-tasks.md',c.D/'tasks.md')
 c.J=c.D/'handoffs.jsonl';c.MAP=mock/'docs/task-map.html';c.F=mock
 c.render.save(mock,c.render.generate(mock),False)
 c.brief=lambda data,role,done,scope:role
 answers=iter(['DISPATCH Probe','Probe cases ready','DISPATCH Forge','var QuestEngine = {};','DISPATCH Sentinel','REVIEW\nwork remains','NEXT Owner\nPending tests'])
 def send(m):
    if 'grant' in m:
        g=m['grant'];return dict(model=g['model'],token=g['token'],text=next(answers))
    if 'ready' in m:return dict(ok=m['ready'])
    return dict(seen=len(c.J.read_text().splitlines())-1)
 c.send=send
 import io
 sys.stdin=io.TextIOWrapper(io.BytesIO(b'{"request":"T001 Build"}\n'*2))
 c.run('copilot/mock','a'*64)
 assert len(c.J.read_text().splitlines())==6
 try:c.run('copilot/mock','a'*64)
 except ValueError as e:assert 'locked' in str(e)
 else:raise AssertionError
 print('PASS synthetic routing, map receipts, replay and prohibited role checks')
