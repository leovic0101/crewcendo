"""Isolated candidate comparison. No writes to ForgeMind or the live decision store."""
from pathlib import Path
import tempfile,json,hashlib,runpy,re,difflib
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-722'
root=Path('/Volumes/dev/development/forgemind/specs/001-local-print')
pins=json.loads((base/'bin/inputs.json').read_text())
def checked(name):
 p=root/name
 assert p.resolve()==p and hashlib.sha256(p.read_bytes()).hexdigest()==pins[str(p)]
 return p.read_text()
old=checked('verify.py')
guide=checked('VALIDATION.md')
spec=checked('spec.md')
a=old.index('    sections = re.split')
b=old.index('    for case_id, _ in rows:',a)
new=old[:a]+r'''    # Bound each scenario to its own heading in the canonical guide format.
    bodies = {}
    current = None
    for line in guide.splitlines():
        if re.match(r'^ {0,3}#{1,3}(?:[ \t]|$)', line):
            current = None
            if re.match(r'^ {0,3}###\s+AT-', line):
                heading = re.fullmatch(r'### (AT-\d+) · (AUTO|HYBRID|MANUAL)', line)
                require(heading and heading[1] not in bodies, 'unexpected or duplicate scenario heading')
                current = heading[1]
                bodies[current] = []
        elif current is not None:
            bodies[current].append(line)
    require(set(bodies) == set(dict(modes)), 'guide mismatch')
    bodies = {key: '\n'.join(lines) for key, lines in bodies.items()}
'''+old[b:]
patch=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/specs/001-local-print/verify.py','b/specs/001-local-print/verify.py'))
path=Path(__file__).with_name('proposed.diff')
if path.exists():assert path.read_text()==patch
else:path.write_text(patch)
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp);(d/'spec.md').write_text(spec);(d/'verify.py').write_text(new)
 matrix=runpy.run_path(str(d/'verify.py'))['matrix']
 def check(text,valid):
  (d/'VALIDATION.md').write_text(text)
  try:result=matrix(d)
  except ValueError:assert not valid
  else:assert valid and len(result)==31
 check(guide,True)
 check(guide+'\n### Additional notes\nSafe text.\n',True)
 sections=list(re.finditer(r'^### (AT-\d+) · (AUTO|MANUAL|HYBRID)$',guide,re.M))
 assert len(sections)==31
 for i,m in enumerate(sections):
  section=guide[m.start():sections[i+1].start() if i<30 else len(guide)]
  line=next(x for x in section.splitlines() if x.startswith('**Scenario and expected result**'))
  for replacement in [line+' changed','### Other section\n\n'+line]:
   check(guide[:m.start()]+guide[m.start():].replace(line,replacement,1),False)
  check(section.replace(m[0],'### '+m[1]+' · ',1)+'\n'+guide,False)
 print('PASS isolated proposal · 31 mismatches, 31 misplaced scenarios, 31 blank-mode duplicates and two valid controls')
