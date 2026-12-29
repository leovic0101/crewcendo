import sys,json
from pathlib import Path
sys.path.insert(0,str(Path.home()/'Documents/Codex'/('Walk-Local-'+sys.argv[1])/'bin'))
import planner as a,guard as g
assert not sys.flags.optimize
bad=next((g.BASE.parent/'Walk-Local-2.1.3/packages').glob('55342*/review.json'))
d=json.loads(bad.read_text())
docs=a.package(d['goal'],d['result'],g.read_policy(),d['run'])
assert 'unit field' in docs['plan.md'] and 'unit field' not in docs['tasks.md'] and 'unit field' not in docs['spec.md']
assert 'SCOPE ALERT' in docs['decision.html'] and 'Remove VER-01 alone' in docs['tasks.md']
print('Off-topic Probe suggestion isolated and flagged')
