import sys,json,sqlite3,tempfile
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-722'
sys.path.insert(0,str(base/'bin'))
import flow as f
g,c=f.g,f.c
m=f.model([str(g.FM),str(g.SC)])
assert m['state']=='Hold' and not m['eligible'] and not m['receipt']
assert b'<form' not in f.render(m) and b'<script' not in f.render(m)
assert m['info']['source']['verdict']['disposition']=='HOLD'
print(m['key'],m['evidence'],m['info']['blocks'])
with tempfile.TemporaryDirectory() as tmp:
 for fn in (lambda:c.Session(m),lambda:c.record(Path(tmp)/'demo.db',m,'ACCEPT'),lambda:c.record(Path(tmp)/'demo.db',m,'DECLINE')):
  try:fn()
  except g.Stop as e:print('Denied',e)
  else:raise AssertionError()
with sqlite3.connect('file:'+str(c.DB)+'?mode=ro',uri=True) as db:
 assert db.execute('pragma integrity_check').fetchone()==('ok',) and db.execute('select count(*) from decisions').fetchone()==(0,)
print('PASS live ledger intact and empty')
