"""Independent executable examples for the inspection design. No product adapters."""
import unittest, secrets, sqlite3, tempfile, shutil
from pathlib import Path

class Ticket:
    def __init__(self,scope):
        self.scope=scope
        self.table={secrets.token_hex(16):i for i in range(8)}
        self.candidate=secrets.token_hex(16)
    def redeem(self,scope,age,candidate,keys):
        table,self.table=self.table,None
        return bool(table and self.scope==scope and 0<=age<30 and candidate==self.candidate
                    and len(keys)==8 and set(keys)==set(table))

class Inspection(unittest.TestCase):
    def test_alias(self):
        scope=('session','job','request',1,1,'policy')
        for bad in ['valid','candidate','duplicate','foreign','timeout',*range(6)]:
            t=Ticket(scope)
            original=list(t.table)
            keys=original.copy()
            s=list(scope)
            if isinstance(bad,int): s[bad]='different'
            if bad=='duplicate':keys[0]=keys[1]
            if bad=='foreign':keys[0]=secrets.token_hex(16)
            self.assertEqual(t.redeem(tuple(s),30 if bad=='timeout' else 1,
                'other' if bad=='candidate' else t.candidate,keys),bad=='valid')
            self.assertFalse(t.redeem(scope,1,t.candidate,original))
    def test_design_scope(self):
        s=Path(__file__).with_name('design.md').read_text()
        for term in ['No destination capability exists','No acceptance writer','No runtime switch',
                     'no sharing or truncation','expire after 30 seconds','freeze','separate authenticated monotonic anchor']:
            self.assertIn(term,s)
        self.assertNotIn('resolves M0-D4',s)
    def test_restart_model(self):
        # Independent integer is a stand-in for the protected checkpoint.
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'journal'
            old=Path(d)/'prior'
            def current():
                db=sqlite3.connect(path)
                try:return db.execute('select max(generation) from journal').fetchone()[0]
                finally:db.close()
            def commit(n):
                db=sqlite3.connect(path)
                try:
                    db.execute('create table if not exists journal(generation integer primary key)')
                    db.execute('insert into journal values (?)',(n,))
                    db.commit()
                finally:db.close()
            commit(1)
            anchor=1
            self.assertEqual(current(),anchor)
            shutil.copyfile(path,old)
            commit(2)
            self.assertNotEqual(current(),anchor)
            anchor=2
            self.assertEqual(current(),anchor)
            shutil.copyfile(old,path)
            self.assertNotEqual(current(),anchor)
    def test_units(self):
        for order in [('select','units'),('units','select')]:
            revision=1
            selected=None
            for op in order:
                if op=='units':revision+=1
                elif revision==1:selected=1
            self.assertEqual(selected,1 if order[0]=='select' else None)
            self.assertNotEqual(selected,revision)
    def test_complete_contract(self):
        s=Path(__file__).with_name('design.md').read_text()
        for letter in 'ABCDEFGHIJKLMNOPQR':
            self.assertEqual(s.count('## '+letter+' · '),1)
        for term in ['ANONYMOUS','source artifact ID','full logical state root','Only prebound job owner','separate opaque UI selection ID',
                     'No positive export','before parsing arguments','No production identities',
                     'End-to-end boundaries','No automatic rebase','No reuse of old IDs']:
            self.assertIn(term,s)
if __name__=='__main__':unittest.main()
