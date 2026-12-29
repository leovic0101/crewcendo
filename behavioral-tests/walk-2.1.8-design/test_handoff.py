"""Follow-up design experiment. No product data, files or printer operations."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from contextlib import closing

def replay(revocation):
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'synthetic.db'
        with closing(sqlite3.connect(path)) as c:
            with c:
                c.execute('create table history(seq integer primary key, event text)')
                c.execute("insert into history(event) values ('published')")
                if revocation:
                    c.execute("insert into history(event) values ('revoked')")
        # New connection with no retained session or authorization cache.
        with closing(sqlite3.connect(path)) as db:
            with db:
                db.execute("insert into history(event) values ('historically complete')")
            events=[r[0] for r in db.execute('select event from history order by seq')]
            legacy=events[-1]=='historically complete'
            def eligible(fresh):
                return legacy and fresh and 'revoked' not in events
            return legacy,eligible(False),eligible(True)

class Decisions(unittest.TestCase):
    def test_revoked(self):
        self.assertEqual(replay(True),(True,False,False))
    def test_fresh(self):
        self.assertEqual(replay(False),(True,False,True))
if __name__=='__main__':unittest.main()
