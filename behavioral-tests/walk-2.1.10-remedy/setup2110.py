import sys,json,hashlib,zipfile,os,subprocess
from pathlib import Path
BASE=Path.home()/'Documents/Codex/Walk-Copilot-2.1.10-1003'
F=Path('/Volumes/dev/development/forgemind')
S=F.parent/'shared-copilot'
HERE=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def sources():
    paths=[F/n for n in ['ForgeMind.code-workspace','AGENTS.md','.github/copilot-instructions.md','.github/instructions/task-map.instructions.md','docs/agents/Team.md','tools/task_map.py','tools/task_map.template.html','docs/agents/m0-04-remediation.md','specs/001-local-print/decisions/0002-m0-demonstration-milestone.md','specs/001-local-print/contracts/m0-interfaces.md','specs/001-local-print/contracts/m0-threat-model.md','tests/test_m0_docs.py','docs/overview.html','docs/architecture.html','.specify/memory/constitution.md','specs/001-local-print/spec.md','specs/001-local-print/tasks.md','specs/001-local-print/plan.md']]
    for role in ['compass','probe','lens','forge','scribe','sentinel','bastion']:
        paths.extend((S/'agents'/(role+'.agent.md'),F/'.github/role-guides'/(role+'.md')))
    return {str(p):sha(p.read_bytes()) for p in paths}
def build(base=BASE,root=F):
    pins=(HERE/'inputs.json').read_bytes()
    if json.loads(pins)!=sources():raise ValueError('project drift')
    base.mkdir(mode=0o700)
    (base/'private').mkdir(mode=0o700)
    b=base/'bin';b.mkdir(mode=0o700)
    for name in ['controller.py','permit.py','inputs.json','repair.py','regress.txt']:
        (b/name).write_bytes((HERE/name).read_bytes())
    renderer=(F/'tools/task_map.py').read_text().replace('ROOT=Path(__file__).resolve().parents[1]','ROOT=Path('+repr(str(root))+')')
    (b/'task_map.py').write_text(renderer.split('if __name__')[0]+'if __name__=="__main__":refresh(True)\n')
    (b/'task_map.template.html').write_bytes((F/'tools/task_map.template.html').read_bytes())
    files=json.dumps({p.name:sha(p.read_bytes()) for p in b.iterdir()},sort_keys=True)
    (b/'files.json').write_text(files)
    for p in b.iterdir():p.chmod(0o400)
    b.chmod(0o500)
    version=json.loads((HERE/'package.json').read_text())['version']
    out=base/'walk-remedy.vsix'
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'+''.join('<Default Extension="'+k+'" ContentType="'+v+'"/>' for k,v in dict(json='application/json',js='application/javascript',py='text/plain',html='text/html',vsixmanifest='text/xml').items())+'</Types>')
        z.writestr('extension.vsixmanifest',f'''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="walk-remedy" Version="{version}" Publisher="shared-copilot-local"/><DisplayName>Walk Compass Remediation</DisplayName><Description>Guarded M0-04 remediation</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.100.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
        z.write(HERE/'package.json','extension/package.json')
        z.writestr('extension/extension.js',(HERE/'extension.js').read_text().replace('BUILD_HASH',sha(files.encode())))
    return sha(files.encode())
if __name__=='__main__':print(build())
