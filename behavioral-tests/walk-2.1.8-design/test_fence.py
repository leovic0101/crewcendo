"""Disposable Mac rehearsal for M0-02. No export path or real job is opened."""
import fcntl
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

WORKER = """
import fcntl,sqlite3,sys
with open('owner.lock','r+b') as lock:
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:
        print('BUSY')
    else:
        db=sqlite3.connect('test.db')
        with db:
            db.execute('BEGIN IMMEDIATE')
            changed=db.execute('UPDATE job SET revision=revision+1 WHERE pending=0').rowcount
        db.close()
        print('CHANGED' if changed else 'FROZEN')
"""
class Rehearsal(unittest.TestCase):
    def test_competing_core_and_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            def competitor():
                return subprocess.check_output([sys.executable,'-IB','-c',WORKER],
                    cwd=tmp,text=True,timeout=5).strip()
            db=sqlite3.connect(Path(tmp)/'test.db')
            try:
                with (Path(tmp)/'owner.lock').open('xb') as lock:
                    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
                    with db:
                        db.execute('CREATE TABLE job(revision INTEGER,pending INTEGER)')
                        db.execute('INSERT INTO job VALUES(1,1)')
                    self.assertEqual(competitor(),'BUSY')
                # Simulate a lost process lease. Reservation must survive.
                self.assertEqual(competitor(),'FROZEN')
                with db:
                    self.assertEqual(db.execute('SELECT * FROM job').fetchall(),[(1,1)])
                    db.execute('UPDATE job SET pending=0 WHERE revision=1 AND pending=1')
                self.assertEqual(competitor(),'CHANGED')
                self.assertEqual(db.execute('SELECT * FROM job').fetchall(),[(2,0)])
            finally:
                db.close()

    def test_optional_rationale(self):
        required={'actor','time','action','revision','evidence','outcome'}
        def record(fields):
            if not required <= fields.keys() <= required|{'rationale'}:
                raise ValueError()
            if 'rationale' in fields and not isinstance(fields['rationale'],str):
                raise ValueError()
            return fields.copy()
        sample=dict(actor='owner',time='2026-12-28T12:00:00Z',action='review',
                    revision=1,evidence='a'*64,outcome='decline')
        self.assertNotIn('rationale',record(sample))
        self.assertEqual(record(dict(sample,rationale='stale'))['rationale'],'stale')
        for field in required:
            with self.assertRaises(ValueError):
                record({k:v for k,v in sample.items() if k!=field})
if __name__=='__main__':
    unittest.main()
