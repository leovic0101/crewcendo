"""Sentinel follow-up checks, external to the frozen evidence."""
import tempfile, hashlib, runpy
from pathlib import Path
root=Path('/Volumes/dev/development/forgemind/specs/001-local-print')
code=(root/'verify.py').read_bytes()
assert hashlib.sha256(code).hexdigest()=='604629ef11d5114bb49577f2a17d2e3f703588f157e229d60f8802fed210da17'
matrix={'__file__':str(root/'verify.py'),'__name__':'test'}
exec(compile(code,'verify.py','exec'),matrix)
check=matrix['matrix']
base=check(root)
spec=(root/'spec.md').read_text()
guide=(root/'VALIDATION.md').read_text()
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)
 for case in base:
  row=next(line for line in spec.splitlines() if line.startswith('| '+case+' |'))
  text=row.split('|')[3].strip()
  new=text+r' A \| B'
  (p/'spec.md').write_text(spec.replace(row,row.replace(text,new)))
  (p/'VALIDATION.md').write_text(guide)
  try:check(p)
  except ValueError as e:assert str(e)==case+': spec and guide texts differ'
  else:raise AssertionError(case)
  (p/'VALIDATION.md').write_text(guide.replace(text,new))
  assert check(p)==base
assert len(base)==31
print('PASS 31 case-specific failures and 31 matching escaped pipes')
