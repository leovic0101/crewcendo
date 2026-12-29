from pathlib import Path
import json,hashlib
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(v,key):
    b=Path.home()/'Documents/Codex'/('Walk-Local-2.1.4.'+str(v))
    p=b/'records'/(key+'.jsonl')
    rows=[json.loads(x) for x in p.read_text().splitlines()]
    assert rows[0]['terminal'] and rows[0]['release']==sha(b/'bin/files.json')
    assert all(not r['tools'] and 'tools' not in r['body'] and len(r['body']['messages'])==2 for r in rows if r['event']=='generation')
    print(v,key,sha(p),rows[-1]['event'])
    return rows
p=run(4,'2bd55ca1dbd540a2a53ba6bcfe968166')
f=run(7,'f4e04c6bf7d24202b8dd0b69fd3e73bc')
s=run(8,'6844c46a46a94ea596c4b0d006e58de2')
assert [r['role'] for x in [p,f,s] for r in x if r['event']=='generation']==['Probe','Forge','Sentinel']
assert p[2]['reply']['mutated'].splitlines()[2] in f[1]['case']['mutated']
assert f[2]['result']=='FAIL' and f[3]['role']=='Forge'
assert s[1]['inputs']['candidate.py']==sha(Path('first.py'))
assert s[1]['checks']['original']['mutation']=='Accepted' and s[1]['checks']['candidate']['mutation'].startswith('Rejected: AT-29')
assert s[-1]['event']=='package'
r=run(12,'bb6d58ca0e434e35a13867d0223f05f2')
assert r[2]['event']=='replay'
table=r[2]['checks']['independent']
assert len(table)==64 and table[0]['passed'] and table[32]['passed']
assert all(not t['passed'] for t in table[1:32]) and all(t['passed'] for t in table[33:])
fm=Path('/Volumes/dev/development/forgemind/specs/001-local-print')
assert sha(fm/'verify.py')==sha(Path('candidate.py'))==r[2]['inputs']['candidate.py']
assert sha(fm/'test_verify.py')==sha(Path('aftertest.py'))
assert all(x.strip() in Path('candidate.py').read_text() for x in f[4]['reply']['insertion'].splitlines())
assert r[-1]['event']=='package' and r[-1]['humanDecision']=='PENDING'
print('Source, regression, live roles and both controls verified')
base=Path.home()/'Documents/Codex/Walk-Local-2.1.4.12'
report=base/'packages/bb6d58ca0e434e35a13867d0223f05f2/review.json'
assert sha(report)==r[-1]['files']['review.json']
v=json.loads(report.read_text())
assert not v['hold'] and v['human']=='PENDING' and v['verdict']['disposition']=='REVIEW'
assert sha(base/'records/bb6d58ca0e434e35a13867d0223f05f2.jsonl')=='0c7055704b06e46b84ecb865f635da23795234846794258cb93a1686576499af'
