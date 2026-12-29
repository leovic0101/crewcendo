from pathlib import Path
import json,hashlib,sys
def check(root):
    sha=lambda b:hashlib.sha256(b).hexdigest()
    rows=[json.loads(x) for x in (root.parent.parent/'records'/(root.name+'.jsonl')).read_text().splitlines()]
    assert rows[0]['release']==sha((root.parent.parent/'bin/files.json').read_bytes())
    assert rows[-1]['event']=='package' and rows[-1]['files']=={p.name:sha(p.read_bytes()) for p in root.iterdir()}
    doc=json.loads((root/'review.json').read_text())
    assert doc['decision']=='PENDING' and doc['run']==root.name
    calls=[x for x in rows if x['event']=='generation']
    assert all(not x['tools'] for x in calls)
    assert calls[1]['role']=='Probe' and calls[1]['priorHash']==None
    assert [x['role'] for x in calls]==['Compass']+[x['role'] for x in doc['result']['completed']]+['Compass']
    for i in doc['ids']:
        assert i in (root/'spec.md').read_text() and i+' → T001 → T002 → T003 · partial' in (root/'tasks.md').read_text()
    print('VS Code' if rows[0]['terminal'] else 'terminal',root.name,doc['task'],doc['ids'],[x['role'] for x in calls],doc['result']['review']['status'],'all file hashes OK')
if __name__=='__main__':
    assert sys.flags.optimize==0
    for p in sys.argv[1:]:check(Path(p))
