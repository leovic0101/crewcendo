"""Compare the frozen held and repaired verifier on the installed regression suite."""
from pathlib import Path
import tempfile,subprocess,hashlib
base=Path.home()/'Documents/Codex/Walk-Copilot-2.1.7-728'
root=Path('/Volumes/dev/development/forgemind/specs/001-local-print')
def checked(p,h):
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for name in ['spec.md','VALIDATION.md']:(d/name).write_bytes((root/name).read_bytes())
 (d/'test_verify.py').write_bytes(checked(root/'test_verify.py','e30efc4aee86d253ddd8516a0e2b9ed7b9629730a13104ae30e770f3478b8549'))
 for path,h,n in [(base/'evidence/previous.py','798d0b73fda6864348ef877cf6c508b87396a1769e31053da3f06a0846c6e8b5',465),(root/'verify.py','604629ef11d5114bb49577f2a17d2e3f703588f157e229d60f8802fed210da17',0)]:
  (d/'verify.py').write_bytes(checked(path,h))
  r=subprocess.run(['/usr/bin/python3','-B','test_verify.py','MatrixAgreement'],cwd=d,capture_output=True,text=True,env={'PATH':'/usr/bin:/bin'})
  assert r.returncode==int(bool(n)) and 'Ran 9 tests' in r.stderr and r.stderr.count('FAIL: ')==n
  if n:assert r.stderr.count('FAIL: test_AT_29_VER_02_malformed_duplicate')==93 and r.stderr.count('FAIL: test_AT_29_VER_02_scenario_ownership')==124 and r.stderr.count('FAIL: test_AT_29_VER_02_setext')==62
  else:assert r.stderr.strip().endswith('OK')
  print(path.name,n,'failed subtests as expected')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for name in ['spec.md','VALIDATION.md','test_verify.py']:(d/name).write_bytes((root/name).read_bytes())
 (d/'verify.py').write_bytes(checked(base.parent/'Walk-Copilot-2.1.7-723/evidence/candidate.py','1f9ce08e046bc4e18a829d81aa01f1a063dc88effff4481afec7150f4367351e'))
 r=subprocess.run(['/usr/bin/python3','-B','test_verify.py','MatrixAgreement'],cwd=d,capture_output=True,text=True,env={'PATH':'/usr/bin:/bin'})
 assert r.returncode==1 and r.stderr.count('ERROR: test_AT_29_VER_02_markdown')==3 and 'FAILED (failures=248, errors=3)' in r.stderr
 print('723 reproduced all three Markdown failures')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for name in ['spec.md','VALIDATION.md','test_verify.py']:(d/name).write_bytes((root/name).read_bytes())
 (d/'verify.py').write_bytes(checked(base.parent/'Walk-Copilot-2.1.7-724/evidence/candidate.py','d0a51253c17df376724bc0d92fde5dc3baf57de9584ebf93d0d5bb768db58b13'))
 r=subprocess.run(['/usr/bin/python3','-B','test_verify.py','MatrixAgreement'],cwd=d,capture_output=True,text=True,env={'PATH':'/usr/bin:/bin'})
 assert r.returncode==1 and r.stderr.count('FAIL: test_AT_29_VER_02_setext')==62 and 'FAILED (failures=248)' in r.stderr
 print('724 reproduced 62 Setext failures')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for name in ['spec.md','VALIDATION.md','test_verify.py']:(d/name).write_bytes((root/name).read_bytes())
 (d/'verify.py').write_bytes(checked(base.parent/'Walk-Copilot-2.1.7-725/evidence/candidate.py','72baa4d75d1c9faa871dcaec10deb06ddfc1c02669b86a2e600328a3235f10b3'))
 r=subprocess.run(['/usr/bin/python3','-B','test_verify.py','MatrixAgreement'],cwd=d,capture_output=True,text=True,env={'PATH':'/usr/bin:/bin'})
 assert r.returncode==1 and r.stderr.count('FAIL: test_AT_29_VER_02_nested_and_continuation')==186 and 'FAILED (failures=186, errors=4)' in r.stderr
 print('725 reproduced 186 nested, multiline and fence failures')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for name in ['spec.md','VALIDATION.md','test_verify.py']:(d/name).write_bytes((root/name).read_bytes())
 (d/'verify.py').write_bytes(checked(base.parent/'Walk-Copilot-2.1.7-726/evidence/candidate.py','f7593f7b4cac2928614ef0b2bbd23c37e1e920996e05478091b05ea9109ed3a5'))
 r=subprocess.run(['/usr/bin/python3','-B','test_verify.py','MatrixAgreement'],cwd=d,capture_output=True,text=True,env={'PATH':'/usr/bin:/bin'})
 assert r.returncode==1 and r.stderr.count('FAIL: test_AT_29_VER_02_nested_and_continuation')==31 and 'FAILED (failures=31, errors=4)' in r.stderr
 print('726 reproduced 31 fence failures')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for name in ['spec.md','VALIDATION.md','test_verify.py']:(d/name).write_bytes((root/name).read_bytes())
 (d/'verify.py').write_bytes(checked(base.parent/'Walk-Copilot-2.1.7-727/evidence/candidate.py','2c08d7739a1b1078059a3742461802516eda0d4efa48ddd92c414e5c086e596c'))
 r=subprocess.run(['/usr/bin/python3','-B','test_verify.py','MatrixAgreement'],cwd=d,capture_output=True,text=True,env={'PATH':'/usr/bin:/bin'})
 assert r.returncode==1 and r.stderr.count('ERROR: test_AT_29_VER_02_setext')==4 and 'FAILED (errors=4)' in r.stderr
 print('727 reproduced four block failures')
