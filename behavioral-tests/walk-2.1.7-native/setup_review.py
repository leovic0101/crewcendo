from gate import *
import sqlite3
os.umask(0o077)
verify()
for n in ['decision.py','report.html','trial.jsonl']:
    p=R/n
    if not p.exists():
        with p.open('xb') as f:f.write(Path(n).read_bytes())
        p.chmod(0o400)
    assert p.read_bytes()==Path(n).read_bytes()
db=R/'decision.db'
if not db.exists():
    with sqlite3.connect(db) as conn:conn.execute(Path('schema.sql').read_text())
