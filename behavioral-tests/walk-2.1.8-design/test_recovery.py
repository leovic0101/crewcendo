"""Disposable SQLite model. A child exits without closing SQLite on either side of commit."""
import os, sqlite3, subprocess, sys, tempfile, unittest
from pathlib import Path
from contextlib import closing

def withdraw(path,point):
    db=sqlite3.connect(path)
    db.execute('PRAGMA synchronous=FULL')
    db.execute('BEGIN IMMEDIATE')
    db.execute('UPDATE exports SET revoked=1 WHERE id=1')
    db.execute("INSERT INTO events VALUES(1,'revoked')")
    if point=='after':db.commit()
    os._exit(31)

def eligible(db,epoch,identity):
    return bool(db.execute("""SELECT 1 FROM exports WHERE id=1 AND epoch=? AND identity=? AND revoked=0
        AND NOT EXISTS (SELECT 1 FROM events WHERE id=1 AND event='revoked')""",(epoch,identity)).fetchone())

class Recovery(unittest.TestCase):
    def trial(self,point):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'demo.db'
            with closing(sqlite3.connect(path)) as db:
                db.executescript("""PRAGMA journal_mode=WAL;
                CREATE TABLE events(id INTEGER,event TEXT);
                CREATE TABLE exports(id INTEGER PRIMARY KEY,epoch INTEGER,identity TEXT, revoked INTEGER);
                INSERT INTO exports VALUES(1,1,'synthetic-pair',0);
                INSERT INTO events VALUES(1,'published');""")
                self.assertTrue(eligible(db,1,'synthetic-pair'))
                self.assertFalse(eligible(db,1,'different'))
            proc=subprocess.run([sys.executable,'-IB',__file__,str(path),point],timeout=5)
            self.assertEqual(proc.returncode,31)
            with closing(sqlite3.connect(path)) as db:
                self.assertEqual(db.execute('PRAGMA integrity_check').fetchone(),('ok',))
                self.assertEqual(db.execute('SELECT revoked FROM exports').fetchone(),(int(point=='after'),))
                self.assertEqual(db.execute("SELECT count(*) FROM events WHERE event='revoked'").fetchone(),(int(point=='after'),))
                with db:db.execute("INSERT INTO events VALUES(1,'historically complete')")
                self.assertFalse(eligible(db,2,'synthetic-pair'))
                if point=='after':self.assertFalse(eligible(db,1,'synthetic-pair'))
    def test_before(self):self.trial('before')
    def test_after(self):self.trial('after')
if __name__=='__main__':
    if len(sys.argv)>1:withdraw(*sys.argv[1:])
    else:unittest.main()
