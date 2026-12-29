"""Presentation boundary example for PLT-05, synthetic data only."""
import unittest

def present(scope, report, sources):
    row=sources.get(report.get('source'))
    if not row or row['scope']!=scope or report.get('scope')!=scope:return None
    if row['digest']!=report.get('sourceDigest') or row['id']!=report['source']:return None
    if report.get('kind') not in ('MEASURED','ESTIMATE'):return None
    return ('DEV SYNTHETIC',row['id'],row['digest'],report['kind'],report['value'])

class Citation(unittest.TestCase):
    def test_sources(self):
        scope=('owner','job',2,'mm')
        row=dict(id='fixture-A',scope=scope,digest='a'*64)
        store={row['id']:row}
        report=dict(source=row['id'],scope=scope,sourceDigest=row['digest'],kind='MEASURED',value=20)
        self.assertEqual(present(scope,report,store),('DEV SYNTHETIC','fixture-A','a'*64,'MEASURED',20))
        self.assertEqual(present(scope,dict(report,kind='ESTIMATE'),store)[3],'ESTIMATE')
        for patch in (dict(source=None),dict(source='forged'),dict(sourceDigest='b'*64),
                      dict(kind='MODEL'),dict(scope=('owner','job',1,'mm'))):
            self.assertIsNone(present(scope,dict(report,**patch),store))
        for i,change in enumerate(('stranger','other-job',3,'inch')):
            wrong=list(scope)
            wrong[i]=change
            self.assertIsNone(present(tuple(wrong),report,store))
        for field in ('scope','id','digest'):
            self.assertIsNone(present(scope,report,{'fixture-A':dict(row,**{field:'changed'})}))
if __name__=='__main__': unittest.main()
