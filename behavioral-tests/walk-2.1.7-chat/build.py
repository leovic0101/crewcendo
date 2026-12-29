import json,sys,os,hashlib,sqlite3,zipfile,stat
from pathlib import Path
here=Path(__file__).resolve().parent
home=Path.home()/'Documents/Codex'
old=home/'Walk-Local-2.1.6'
base=home/'Walk-Local-2.1.7'
def need(x):
    if not x:raise ValueError('unexpected release input')
def digest(b):return hashlib.sha256(b).hexdigest()
def build():
    src=old/'bin'
    raw=(src/'files.json').read_bytes()
    need(digest(raw)=='cbfa509cc779f5d09f1d9a285ac38a93771ff4bca4434551a2a0200e9a8be1ba')
    files={}
    for name,h in json.loads(raw).items():
        content=(src/name).read_bytes()
        need(digest(content)==h)
        files[name]=content
    for name,h in json.loads(files['inputs.json']).items():
        path=Path(name)
        need(path.resolve()==path and digest(path.read_bytes())==h)
    files['intake.py']=(here/'intake.py').read_bytes()
    files['guard.py']=files['guard.py'].replace(old.name.encode(),base.name.encode()).replace(b"'test_guard.py'])",b"'test_guard.py','intake.py'])")
    files['flow.py']=files['flow.py'].replace(b'2.1.6',b'2.1.7').replace(b'Final work decision (operator only)',b'Final work decision (operator only) in the command palette')
    files['files.json']=(json.dumps({k:digest(v) for k,v in files.items()},indent=2)+'\n').encode()
    return files
def write(p,b):
    with p.open('xb') as fp:fp.write(b)
    p.chmod(0o400)
def main(op):
    os.umask(0o077)
    files=build()
    if op=='install':
        base.mkdir(mode=0o700)
        for name in ['bin','private','evidence','reports','records','packages','tools']:(base/name).mkdir(mode=0o700)
        for k,v in files.items():write(base/'bin'/k,v)
        for p in (old/'evidence').iterdir():write(base/'evidence'/p.name,p.read_bytes())
        for k in ['build.py','package.json','extension.js','intake.py','schema.sql','test_chat.py','audit.py']:write(base/'tools'/k,(here/k).read_bytes())
        db=sqlite3.connect(base/'private/decisions.db')
        db.execute((here/'schema.sql').read_text());db.commit();db.close()
    for k,v in files.items():
        p=base/'bin'/k
        need(p.resolve()==p and p.read_bytes()==v and stat.S_IMODE(p.stat().st_mode)==0o400)
    pin=digest(files['files.json'])
    if op=='install':
        js=(here/'extension.js').read_text().replace('BUILD_DIGEST',pin)
        with zipfile.ZipFile(base/'walk-compass-2.1.7.vsix','x',compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr('extension/package.json',(here/'package.json').read_bytes())
            z.writestr('extension/extension.js',js)
            z.writestr('[Content_Types].xml','''<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="json" ContentType="application/json"/><Default Extension="js" ContentType="application/javascript"/><Default Extension="vsixmanifest" ContentType="text/xml"/></Types>''')
            z.writestr('extension.vsixmanifest','''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="walk-compass" Version="2.1.701" Publisher="shared-copilot-local"/><DisplayName>Walk Compass for ForgeMind</DisplayName><Description>Local guarded chat</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.100.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
    print(pin)
if __name__=='__main__':main(sys.argv[1])
