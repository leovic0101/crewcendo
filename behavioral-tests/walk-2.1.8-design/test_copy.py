"""Synthetic demonstration of the scope of withdrawal. No actual export."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3, unittest
from contextlib import closing
from hashlib import sha256

class Copies(unittest.TestCase):
    def test_withdrawal(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            blob=b'DEV synthetic example'
            digest=sha256(blob).hexdigest()
            def allowed(db):
                return db is not None and db.execute("SELECT count(*) FROM journal WHERE event='withdrawn'").fetchone()==(0,)
            with closing(sqlite3.connect(root/'sample.db')) as db:
                db.execute('CREATE TABLE journal(event TEXT)')
                self.assertTrue(allowed(db))
                for name in ('published','copy'):
                    (root/name).write_bytes(blob)
                    (root/(name+'.sha256')).write_text(digest)
                with db:db.execute("INSERT INTO journal VALUES ('withdrawn')")
            with closing(sqlite3.connect(root/'sample.db')) as db:
                self.assertFalse(allowed(db))
                with db:db.execute("INSERT INTO journal VALUES ('historical completion')")
                self.assertFalse(allowed(db))
                if allowed(db):(root/'second').write_bytes(blob)
                self.assertFalse((root/'second').exists())
            self.assertFalse(allowed(None))
            for name in ('published','copy'):
                self.assertEqual(sha256((root/name).read_bytes()).hexdigest(),digest)
                self.assertEqual((root/(name+'.sha256')).read_text(),digest)
if __name__=='__main__':unittest.main()
