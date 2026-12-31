"""Initialize or check the standalone project documents and product views. Uses the standard library."""
import argparse,html,re,sys,shutil
from pathlib import Path
from html.parser import HTMLParser
HERE=Path(__file__).resolve().parent
FILES={'executive-summary.html':['purpose','audience','problem','goals','outcome'],
       'architecture-and-design.html':['components','flow','patterns','trust','failure','tradeoffs']}
class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.diagram=False
        self.errors=[]
        self.text=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        self.ids.add(a.get('id'))
        if tag in ('figure','svg') and (a.get('aria-label') or a.get('aria-labelledby')):self.diagram=True
        if tag in ('iframe','object','embed','link','base','form') or any(k in ('src','srcset','href','xlink:href','poster') and not (v or '').startswith(('#','data:image/')) for k,v in attrs):
            self.errors.append('external or embedded dependency '+tag)
    def handle_data(self,data):self.text.append(data)
def run(root,init):
    if not root.is_dir() or root.is_symlink():raise ValueError('Choose an existing project folder')
    root=root.resolve()
    index=root/'docs'
    if index.is_symlink():raise ValueError('Linked docs folder refused')
    if init:index.mkdir(exist_ok=True)
    sys.path.insert(0,str(HERE.parents[1]/'task-map'))
    import product
    errors=[]
    for name,sections in FILES.items():
        f=index/name
        if f.is_symlink():raise ValueError('Linked document refused')
        if init:
            if f.exists():
                print('Preserved',name)
                continue
            data=(HERE/name).read_text(encoding='utf8').replace('PROJECT_NAME',html.escape(root.name))
            with f.open('x',encoding='utf8') as out:out.write(data)
            print('Created draft',name)
            continue
        if not f.is_file():
            errors.append('Missing '+name)
            continue
        data=f.read_text(encoding='utf8')
        audit=Audit()
        audit.feed(data)
        if 'DRAFT_FIELD' in data or 'PROJECT_NAME' in data:audit.errors.append('replace draft fields')
        if product.gate.BEGIN.decode() not in data:audit.errors.append('missing managed dependency diagram')
        if not audit.diagram:audit.errors.append('add a labelled diagram')
        if re.search(r'@import|url\(\s*["\x27]?(?!data:|#)[^)]',data,re.I):audit.errors.append('review CSS dependencies')
        for key in sections:
            if key not in audit.ids:audit.errors.append('missing section '+key)
        errors.extend(name+' · '+x for x in audit.errors)
    if errors:raise ValueError("\n".join(errors))
    if init:
        folder=root/'.github/instructions'
        if (root/'.github').is_symlink() or folder.is_symlink():raise ValueError('Linked instructions refused')
        folder.mkdir(exist_ok=True,parents=True)
        target=folder/'completion.instructions.md'
        if target.is_symlink():raise ValueError('Linked instructions refused')
        if not target.exists():
            with target.open('xb') as output:output.write((HERE/'completion.instructions.md').read_bytes())
        product.refresh(root,init=True)
        if any((root/'specs').glob('*/tasks.md')) and not (index/'task-map.html').exists():
            product.render.save(root,product.render.generate(root),False)
    else:
        if any((root/'specs').glob('*/tasks.md')):
            product.render.save(root,product.render.generate(root),True)
        product.refresh(root,check=True)
        data=product.model(root)
        if any(f['state']=='Draft' for f in data['features']):errors.append('Complete the draft product plan')
        if data['unmapped']:errors.append('Unmapped tasks in product plan')
    if errors:raise ValueError('\n'.join(errors))
    if not init:print('Document structure passed. Check meaning and offline rendering separately.')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['init','check'])
    p.add_argument('project',type=Path)
    args=p.parse_args()
    try:run(args.project,args.action=='init')
    except (ValueError,OSError) as exc:p.error(str(exc))
