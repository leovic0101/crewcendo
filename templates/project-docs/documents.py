"""Initialize or check the two standalone project documents. Uses the standard library."""
import argparse,html,re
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
        if not audit.diagram:audit.errors.append('add a labelled diagram')
        if re.search(r'@import|url\(\s*["\x27]?(?!data:|#)[^)]',data,re.I):audit.errors.append('review CSS dependencies')
        for key in sections:
            if key not in audit.ids:audit.errors.append('missing section '+key)
        errors.extend(name+' · '+x for x in audit.errors)
    if errors:raise ValueError('\n'.join(errors))
    if not init:print('Document structure passed. Check meaning and offline rendering separately.')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['init','check'])
    p.add_argument('project',type=Path)
    args=p.parse_args()
    try:run(args.project,args.action=='init')
    except (ValueError,OSError) as exc:p.error(str(exc))
