"""Independent read-only replay of the two cases raised by Sentinel. Run with -I -B."""
import tempfile,runpy,json,hashlib
from pathlib import Path
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-722'
root=Path('/Volumes/dev/development/forgemind/specs/001-local-print')
pins=json.loads((base/'bin/inputs.json').read_text())
def checked(name):
 p=root/name
 assert p.resolve()==p and hashlib.sha256(p.read_bytes()).hexdigest()==pins[str(p)]
 return p.read_text()
src=checked('verify.py')
spec=checked('spec.md')
guide=checked('VALIDATION.md')
section=guide[guide.index('### AT-29 · AUTO'):guide.index('### AT-30 ·')]
line=next(x for x in section.splitlines() if x.startswith('**Scenario and expected result**'))
cases={'unchanged':guide,'mismatch control':guide.replace(line,line+' changed',1),
'blank mode duplicate':section.replace('AT-29 · AUTO','AT-29 · ')+guide,
'unrelated heading':guide.replace(line,'### Other section\n\n'+line,1)}
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp);(d/'spec.md').write_text(spec);(d/'verify.py').write_text(src)
 matrix=runpy.run_path(str(d/'verify.py'))['matrix']
 for name,text in cases.items():
  (d/'VALIDATION.md').write_text(text)
  try:res=matrix(d)
  except ValueError as e:
   print(name,'rejected',e)
   assert name!='unchanged'
  else:
   assert len(res)==31 and name!='mismatch control'
   print(name,'passed 31 rows', 'DEFECT' if name!='unchanged' else 'control')
