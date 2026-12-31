"""Only fixed test source and locally enumerated rules enter a private test run."""
import json,hashlib,subprocess,sys
from pathlib import Path

TARGET='tests/test_m0_style_guard.py'
EXTRA={'transparent':'#evidence li { opacity: 0 }','collapsed':'#evidence li { display: none }','invisible':'#evidence { visibility: hidden }'}
def choice(text):
    if text not in ['APPLY '+k for k in EXTRA]:
        raise ValueError('invalid repair choice')
    return text.split()[1]

def render(binpath,key,green):
    template=(binpath/'regression.txt').read_text()
    body=template.replace('EXTRA_RULE',EXTRA[key])
    if green:body=body.replace('    # GUARD',(binpath/'guard.txt').read_text().rstrip())
    return body

def test(binpath,folder,data,root,key,green):
    folder.mkdir(mode=0o700)
    for relative in ['tests/test_m0_docs.py','docs/overview.html','docs/architecture.html']+[
        'specs/001-local-print/'+p for p in ['tasks.md','plan.md','spec.md','contracts/m0-interfaces.md','contracts/m0-threat-model.md','decisions/0002-m0-demonstration-milestone.md']]:
        dest=folder/relative
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(data[str(root/relative)])
    src=render(binpath,key,green)
    target=folder/TARGET
    target.write_text(src)
    proc=subprocess.run([sys.executable,'-IB','-m','unittest','discover','-s','tests','-p',target.name,'-v'],
        cwd=folder,env={'PATH':'/usr/bin:/bin','LANG':'en_US.UTF-8'},capture_output=True,timeout=12)
    log=proc.stderr.decode()
    (folder/'test.log').write_text(log)
    if target.read_text()!=src or 'Ran 2 tests' not in log or (green and (proc.returncode or not log.endswith('OK\n'))) or (not green and
       (proc.returncode!=1 or 'FAILED (failures=10)' not in log or log.count('ValueError not raised')!=10)):
        raise ValueError('unexpected regression result')
    return hashlib.sha256(src.encode()).hexdigest()
