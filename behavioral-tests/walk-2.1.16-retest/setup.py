import sys,json,hashlib,zipfile,os,subprocess
from pathlib import Path
BASE=Path.home()/'Documents/Codex/Walk-Copilot-2.1.16-1603'
F=Path('/Volumes/dev/development/PromptQuest')
S=F.parent/'Crewcendo'
HERE=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def sources():
    paths=[S/'Crewcendo.code-workspace',F/'specs/001-flight/spec.md',F/'engine.js',S/'specs/product-plan.json']
    paths.extend([F/'app.js',F/'PromptQuest.html',HERE/'integration.cjs',HERE/'browser-check.json'])
    paths.extend(S/'specs/026-repair-retest'/n for n in ['tasks.md','spec.md','plan.md'])
    paths.extend(S/'agents'/(r+'.agent.md') for r in ['compass','forge','probe','sentinel'])
    paths.extend(S/'task-map'/n for n in ['map.html','events.py','render.py','product.py','product.html','dependencies.html','gate.py'])
    return {str(p):sha(p.read_bytes()) for p in paths}
def build(base=BASE,root=F):
    pins=(HERE/'inputs.json').read_bytes()
    if json.loads(pins)!=sources():raise ValueError('project drift')
    base.mkdir(mode=0o700)
    (base/'private').mkdir(mode=0o700)
    b=base/'bin';b.mkdir(mode=0o700)
    for name in ['controller.py','permit.py','inputs.json','runner.py','worker.c']:
        (b/name).write_bytes((HERE/name).read_bytes())
    for n in ['map.html','events.py','render.py','product.py','product.html','dependencies.html','gate.py']:
        (b/n).write_bytes((S/'task-map'/n).read_bytes())
    archive=Path(sys.argv[1]).resolve(strict=True)
    if sha(archive.read_bytes())!='b376e839b322978313d929fd20663b11ba58b75df5a46c126dd19ea2fa70ad2a':raise ValueError('QuickJS source drift')
    subprocess.run(['/usr/bin/tar','xf',str(archive)],cwd=base,check=True)
    src=base/'quickjs-2026-06-04'
    subprocess.run(['/usr/bin/clang','-O1','-I.', '-DCONFIG_VERSION="2026-06-04"',str(b/'worker.c'),'quickjs.c','dtoa.c','libregexp.c','libunicode.c','cutils.c','-o',str(b/'worker')],cwd=src,check=True)
    files=json.dumps({p.name:sha(p.read_bytes()) for p in b.iterdir()},sort_keys=True)
    (b/'files.json').write_text(files)
    for p in b.iterdir():p.chmod(0o500 if p.name=='worker' else 0o400)
    b.chmod(0o500)
    version=json.loads((HERE/'package.json').read_text())['version']
    out=base/'walk-retest.vsix'
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'+''.join('<Default Extension="'+k+'" ContentType="'+v+'"/>' for k,v in dict(json='application/json',js='application/javascript',py='text/plain',html='text/html',vsixmanifest='text/xml').items())+'</Types>')
        z.writestr('extension.vsixmanifest',f'''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="walk-retest" Version="{version}" Publisher="shared-copilot-local"/><DisplayName>Crewcendo Retest</DisplayName><Description>Supervised development coordination</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.100.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
        z.write(HERE/'package.json','extension/package.json')
        z.writestr('extension/extension.js',(HERE/'extension.js').read_text().replace('BUILD_HASH',sha(files.encode())))
    return sha(files.encode())
if __name__=='__main__':print(build())
