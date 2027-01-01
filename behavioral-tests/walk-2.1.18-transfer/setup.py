import sys,json,hashlib,zipfile,os,subprocess
from pathlib import Path
BASE=Path.home()/'Documents/Codex/Walk-Copilot-2.1.18-1805'
F=Path('/Volumes/dev/development/Crewcendo')
S=F.parent/'Crewcendo'
HERE=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def enrollment():
    profile=json.loads((HERE/'profile.json').read_text())
    if profile['permissions']!=['policy-read','synthetic-review']:raise ValueError('permissions')
    roots=[str(S.parent/x) for x in profile['roots']]
    workspace=Path(roots[0])/profile['workspace']
    if any(Path(p).resolve()!=Path(p) or S.parent not in Path(p).parents for p in roots+[str(workspace)]):raise ValueError('root')
    if [str((workspace.parent/x['path']).resolve()) for x in json.loads(workspace.read_text())['folders']]!=roots:raise ValueError('folders')
    return profile,roots,workspace
def sources():
    paths=[S/'Crewcendo.code-workspace',S/'specs/product-plan.json']
    paths.extend(S/'specs/028-forgemind-transfer'/n for n in ['tasks.md','spec.md','plan.md'])
    paths.extend(S/'agents'/(r+'.agent.md') for r in ['compass','forge','anchor','probe','sentinel','atlas','bastion','lens','scribe'])
    paths.extend(S/'task-map'/n for n in ['map.html','events.py','render.py','product.py','product.html','dependencies.html','gate.py'])
    paths.extend(S/'.github/role-guides'/(r+'.md') for r in ['compass','forge','anchor','probe','sentinel','atlas','bastion','lens','scribe'])
    paths.extend(S/n for n in ['.github/copilot-instructions.md','crawl/specs/001-crawl/spec.md','crawl/specs/001-crawl/plan.md','.github/instructions/completion.instructions.md'])
    profile,roots,workspace=enrollment()
    target=workspace.parent
    paths.extend([workspace,HERE/'profile.json',HERE/'extension.js',HERE/'test_profile.cjs',HERE/'enrollment.txt',target/'.vscode/settings.json'])
    paths.extend(target/n for n in profile['policy']+list(profile['sections']))
    paths.extend(target/'.github/role-guides'/(r+'.md') for r in ['compass','forge','anchor','probe','sentinel','atlas','bastion','lens','scribe'])
    return {str(p):sha(p.read_bytes()) for p in paths}
def build(base=BASE,root=F):
    pins=(HERE/'inputs.json').read_bytes()
    if json.loads(pins)!=sources():raise ValueError('project drift')
    base.mkdir(mode=0o700)
    (base/'private').mkdir(mode=0o700)
    b=base/'bin';b.mkdir(mode=0o700)
    for name in ['test_delivery.py','profile.json','controller.py','permit.py','inputs.json','runner.py','install.py','browser.cjs','lens.html','sample.json','baseline.html']:
        (b/name).write_bytes((HERE/name).read_bytes())
    for n in ['map.html','events.py','render.py','product.py','product.html','dependencies.html','gate.py']:
        (b/n).write_bytes((S/'task-map'/n).read_bytes())
    files=json.dumps({p.name:sha(p.read_bytes()) for p in b.iterdir()},sort_keys=True)
    (b/'files.json').write_text(files)
    for p in b.iterdir():p.chmod(0o500 if p.name=='worker' else 0o400)
    b.chmod(0o500)
    version=json.loads((HERE/'package.json').read_text())['version']
    out=base/'walk-transfer.vsix'
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'+''.join('<Default Extension="'+k+'" ContentType="'+v+'"/>' for k,v in dict(json='application/json',js='application/javascript',py='text/plain',html='text/html',vsixmanifest='text/xml').items())+'</Types>')
        z.writestr('extension.vsixmanifest',f'''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="walk-transfer" Version="{version}" Publisher="shared-copilot-local"/><DisplayName>Crewcendo Transfer</DisplayName><Description>Supervised development coordination</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.100.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
        z.write(HERE/'package.json','extension/package.json')
        z.writestr('extension/extension.js',(HERE/'extension.js').read_text().replace('BUILD_HASH',sha(files.encode())).replace('WORKSPACE_PROFILE',json.dumps(enrollment()[0])))
    return sha(files.encode())
if __name__=='__main__':print(build())
