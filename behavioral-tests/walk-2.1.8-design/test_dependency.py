"""Offline release-policy rehearsal with synthetic inputs only."""
import unittest
from hashlib import sha256

def digest(b):return sha256(b).hexdigest()
def admit(files,record,*,reviewed=True,critical=False,signed=True,high_sensitive=False,offline_snapshot=True,privileged=()):
    if not (reviewed and signed and offline_snapshot) or critical or high_sensitive:return False
    if set(files)!=set(record):return False
    if any(digest(data)!=record[k] for k,data in files.items()):return False
    return not any(name in privileged for name in files)

class Intake(unittest.TestCase):
    def test_each_gate(self):
        fixture={'geometry':b'synthetic component'}
        record={k:digest(v) for k,v in fixture.items()}
        self.assertTrue(admit(fixture,record))
        for fault in [dict(reviewed=False),dict(signed=False),dict(critical=True),dict(high_sensitive=True),
                      dict(offline_snapshot=False),dict(privileged=('geometry',))]:
            with self.subTest(fault=fault):self.assertFalse(admit(fixture,record,**fault))
    def test_drift(self):
        record={'geometry':digest(b'fixture')}
        for case in [{},{'geometry':b'altered'},{'geometry':b'fixture','extra':b'other'}]:
            self.assertFalse(admit(case,record))
    def test_decision_evidence(self):
        evidence=b'synthetic review v1'
        original=dict(actor='owner',time='2026-12-28T19:00:00Z',action='review',revision=1,
                      digest=digest(evidence),outcome='decline',request='req1',policy=2)
        def replay(row,blob):
            return original.keys()<=row.keys()<=original.keys()|{'rationale'} and all(
              row[k]==v for k,v in original.items()) and digest(blob)==row['digest']
        self.assertTrue(replay(original,evidence))
        self.assertTrue(replay(dict(original,rationale='recheck'),evidence))
        self.assertFalse(replay(original,evidence+b'!'))
        for k in original:
            self.assertFalse(replay({n:v for n,v in original.items() if n!=k},evidence))
if __name__=='__main__':unittest.main()
