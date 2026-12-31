"""Build a VSIX with fixed approved roots and a private copy of the reviewed renderer."""
from pathlib import Path
import argparse, json, zipfile
HERE=Path(__file__).resolve().parent
def build(out,roots,forge):
    registry={}
    for p in roots:
        p=p.resolve(strict=True)
        if not (p/'specs').is_dir() or (p/'specs').is_symlink():raise ValueError('Expected local specs folder')
        registry[str(p)]='standard'
    if forge: registry[str(forge.resolve(strict=True))]='forgemind'
    version=json.loads((HERE/'package.json').read_text())['version']
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'+''.join('<Default Extension="'+k+'" ContentType="'+v+'"/>' for k,v in dict(json='application/json',js='application/javascript',py='text/plain',html='text/html',vsixmanifest='text/xml').items())+'</Types>')
        z.writestr('extension.vsixmanifest',f'''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="team-task-map" Version="{version}" Publisher="shared-copilot-local"/><DisplayName>Team Task Maps</DisplayName><Description>Local task maps for enrolled projects</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.90.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
        z.writestr('extension/roots.json',json.dumps(registry))
        for item in ('package.json','extension.js','render.py','map.html','events.py','product.py','gate.py','product.html','dependencies.html'):
            z.write(HERE/item,'extension/'+item)
        if forge:
            src=(forge/'tools/task_map.py').read_text()
            if (HERE/'events.py').read_text() not in src:raise ValueError('Adapter event schema mismatch')
            src=src.replace('ROOT=Path(__file__).resolve().parents[1]','import sys\nROOT=Path(sys.argv[1]).resolve(strict=True)')
            src=src.replace('    parser=argparse.ArgumentParser()',"""    if SPEC.resolve()!=SPEC or any((SPEC/n).is_symlink() or not (SPEC/n).is_file() for n in ('tasks.md','plan.md')):
        raise ValueError('Invalid source')
    parser=argparse.ArgumentParser()
    parser.add_argument('root')""")
            if 'ROOT=Path(sys.argv[1])' not in src:raise ValueError('Review ForgeMind adapter')
            z.writestr('extension/fm/task_map.py',src)
            z.write(forge/'tools/task_map.template.html','extension/fm/task_map.template.html')
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('output',type=Path)
    cli.add_argument('projects',nargs='+',type=Path)
    cli.add_argument('--forge',type=Path)
    a=cli.parse_args()
    build(a.output,a.projects,a.forge)
