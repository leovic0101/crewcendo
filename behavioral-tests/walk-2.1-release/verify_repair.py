import sys,json,hashlib
from pathlib import Path
assert not sys.flags.optimize
sha=lambda b:hashlib.sha256(b).hexdigest()
for arg in sys.argv[1:]:
 root=Path(arg).resolve().parent
 v=json.loads(Path(arg).read_text())
 rows=[json.loads(s) for s in (root.parent.parent/'records'/(root.name+'.jsonl')).read_text().splitlines()]
 assert rows[-1]['files']=={x.name:sha(x.read_bytes()) for x in root.iterdir()}
 assert rows[0]['release']==sha((root.parent.parent/'bin/files.json').read_bytes())
 expected=['Probe','Forge','Sentinel'] if v['missing'] else ['Probe','Sentinel']
 assert [r['role'] for r in rows if r['event']=='generation' and r['tools']==[]]==expected
 assert v['decision']=='PENDING' and v['status']=='TRACE_MATCH'
 assert any(p.read_bytes()==(root/'tasks.md').read_bytes() for p in root.parents[2].glob('Walk-Local-2.1.4*/packages/'+v['source']+'/tasks.md'))
 assert sha((root/'before.md').read_bytes())==v['before'] and sha((root/'tasks.md').read_bytes())==v['after']
 assert (v['before']!=v['after'])==bool(v['repairs'])
 print(root.name,rows[0]['terminal'],v['mode'],v['repairs'],v['status'],expected)
