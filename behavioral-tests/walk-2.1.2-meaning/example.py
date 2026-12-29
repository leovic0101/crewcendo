"""Offline contrast test. Never edits the ForgeMind checkout."""
import json,runpy,hashlib
from pathlib import Path
fm=Path('/Volumes/dev/development/forgemind')
source=fm/'tests/test_m0_scope.py'
if hashlib.sha256(source.read_bytes()).hexdigest()!='5af96f6733b74cb3b34cf3c57ab559e4ce2b5ec04659a56ac3fa24842c0e587e':raise RuntimeError('Review changed validator first')
v=runpy.run_path(str(source))
path=v['MANIFEST']
raw=path.read_bytes()
needed=v['header_links']((v['FEATURE']/'tasks.md').read_text(),(v['FEATURE']/'spec.md').read_text())
check=v['validate_scope']
def draft(row):
    return bool(row) and all(x=='partial' for x in row.values())
check(raw,needed)
fixture=json.loads(raw)
row=fixture['tasks']['M0-03']
assert draft(row) and set(row)=={'VER-01','VER-02','AT-29'}
print('Complete row / both succeed')
del row['VER-01']
assert draft(row)
try:check(json.dumps(fixture),needed)
except ValueError as e:
    assert str(e)=='missing mapping: M0-03 VER-01'
    print('Draft succeeds / actual checker rejects /',e)
else:raise RuntimeError('expected a rejection')
assert path.read_bytes()==raw
