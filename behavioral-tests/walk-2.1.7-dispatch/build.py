import json,sys,os,hashlib,sqlite3,zipfile,stat
from pathlib import Path
here=Path(__file__).resolve().parent
home=Path.home()/'Documents/Codex'
old=home/'Walk-Local-2.1.7'
base=home/'Walk-Dispatch-2.1.7'
def need(x):
    if not x:raise ValueError('unexpected release input')
def digest(b):return hashlib.sha256(b).hexdigest()
def build():
    src=old/'bin'
    raw=(src/'files.json').read_bytes()
    need(digest(raw)=='7526ea527d1a679d7815fe8d0bc4da2da31e78a054ee782b5570312de65d7dbd')
    files={}
    for name,h in json.loads(raw).items():
        content=(src/name).read_bytes()
        need(digest(content)==h)
        files[name]=content
    for name,h in json.loads(files['inputs.json']).items():
        path=Path(name)
        need(path.resolve()==path and digest(path.read_bytes())==h)
    files['intake.py']=(here/'intake.py').read_bytes()
    for name in ['broker.py','permit.py']:files[name]=(here/name).read_bytes()
    def change(name,old,new):
        need(files[name].count(old)==1)
        files[name]=files[name].replace(old,new)
    change('guard.py',old.name.encode(),base.name.encode())
    change('guard.py',b"'intake.py'])",b"'intake.py','permit.py','broker.py'])")
    change('guard.py',b'def exchange(body=None):',b'controller=None\ndef exchange(body=None):')
    change('guard.py',b"        else:conn.request('POST'",b"        else:\n            need(controller is not None,'no authority')\n            controller.consume(body)\n            conn.request('POST'")
    change('guard.py',b'        return decode(data)',b'        if body is not None:controller.sent()\n        return decode(data)')
    change('flow.py',b'    def one(event):',b'    import broker\n    broker.audit(rows,key,team)\n    def one(event):')
    change('flow.py',b'Walk 2.1.7 - Final work decision',b'Walk Guard: Final work decision')
    change('flow.py',b'COMPASS</small>',b'INDEPENDENT CONTROLLER</small>')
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
        for k in ['build.py','package.json','extension.js','intake.py','schema.sql','test_chat.py','audit.py','broker.py','permit.py']:write(base/'tools'/k,(here/k).read_bytes())
        db=sqlite3.connect(base/'private/decisions.db')
        db.execute((here/'schema.sql').read_text());db.commit();db.close()
    for k,v in files.items():
        p=base/'bin'/k
        need(p.resolve()==p and p.read_bytes()==v and stat.S_IMODE(p.stat().st_mode)==0o400)
    pin=digest(files['files.json'])
    if op=='install':
        js=(here/'extension.js').read_text().replace('BUILD_DIGEST',pin)
        with zipfile.ZipFile(base/'walk-dispatch-2.1.7.vsix','x',compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr('extension/package.json',(here/'package.json').read_bytes())
            z.writestr('extension/extension.js',js)
            z.writestr('[Content_Types].xml','''<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="json" ContentType="application/json"/><Default Extension="js" ContentType="application/javascript"/><Default Extension="vsixmanifest" ContentType="text/xml"/></Types>''')
            z.writestr('extension.vsixmanifest','''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="walk-dispatch" Version="2.1.711" Publisher="shared-copilot-local"/><DisplayName>Walk Guard for ForgeMind</DisplayName><Description>Local guarded chat</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.100.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
    print(pin)
if __name__=='__main__':main(sys.argv[1])
