import sys,unittest,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from summary import summary,L

class Summary(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.state=Path(temp.name).resolve()
        with L.transaction(self.state,True):pass
    def offer(self,db,n):
        L.append(db,'offer',str(n)*24,dict(sender='Compass',recipient='Atlas',reference='TASK-0001',subject='question'))
    def test_empty(self):
        out=summary(self.state)
        self.assertEqual(out['pending'],0)
        self.assertEqual(len(out['recipients']),10)
        self.assertFalse(any(out['recipients'].values()))
    def test_lifecycle(self):
        with L.transaction(self.state) as db:
            for i in range(3):self.offer(db,i)
            L.append(db,'cancel','0'*24,'Compass')
            L.append(db,'ack','1'*24,'Atlas')
        out=summary(self.state)
        self.assertEqual((out['pending'],out['recipients']['Atlas']),(1,1))
    def test_privacy(self):
        with L.transaction(self.state) as db:
            self.offer(db,1)
            before=L.snapshot(db)
        counts={r:int(r=='Atlas') for _,r in L.ROUTES}
        self.assertEqual(summary(self.state),dict(pending=1,recipients=counts))
        with L.transaction(self.state) as db:self.assertEqual(before,L.snapshot(db))
    def test_integrity(self):
        with L.transaction(self.state) as db:self.offer(db,1)
        with L.connect(self.state/L.DB) as db:db.execute("UPDATE messages SET state='CANCELLED'")
        with self.assertRaises(ValueError):summary(self.state)
if __name__=='__main__':unittest.main(verbosity=2)
