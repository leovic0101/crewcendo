"""Disposable counterexamples for the denial postconditions in ADR 006."""
import unittest,sqlite3,hashlib,json

def digest(db):
    state=[db.execute('SELECT * FROM '+name+' ORDER BY 1').fetchall()
           for name in ('jobs','audit')]
    return hashlib.sha256(json.dumps(state).encode()).hexdigest()

class Denial(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.executescript("""CREATE TABLE jobs(id PRIMARY KEY, revision, choice);
          INSERT INTO jobs VALUES(1,1,NULL);
          CREATE TABLE audit(sequence INTEGER PRIMARY KEY,actor,category);""")
        self.anchor=digest(self.db)
    def job(self):
        return self.db.execute('SELECT * FROM jobs').fetchall()
    def test_logged_denial(self):
        for actor in ('ANONYMOUS','owner'):
            initial=self.job()
            old=self.anchor
            with self.db:
                self.db.execute('INSERT INTO audit(actor,category) VALUES (?,?)',(actor,'DENIED'))
            self.assertEqual(initial,self.job())
            current=digest(self.db)
            self.assertNotEqual(old,current)
            self.anchor=current
            self.assertEqual(digest(self.db),self.anchor)
        self.assertEqual(self.db.execute('SELECT count(*) FROM audit').fetchone()[0],2)
    def test_failed_audit(self):
        initial=self.job()
        with self.assertRaises(sqlite3.IntegrityError),self.db:
            self.db.execute("INSERT INTO audit VALUES(1,'ANONYMOUS','DENIED')")
            self.db.execute("INSERT INTO audit VALUES(1,'ANONYMOUS','DENIED')")
        self.assertEqual(initial,self.job())
        self.assertEqual(self.anchor,digest(self.db))
    def test_bad_mutation(self):
        initial=self.job()
        with self.db:
            self.db.execute('UPDATE jobs SET revision=revision+1')
        self.assertNotEqual(initial,self.job())
        self.assertNotEqual(digest(self.db),self.anchor)
if __name__=='__main__':unittest.main()
