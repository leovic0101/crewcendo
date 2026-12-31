"""Render two offline views of one owner-maintained product plan."""
import argparse,base64,datetime,hashlib,json,os,re,sys,tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import render,gate
PLAN='specs/product-plan.json'
# Pre-policy decisions are immutable migration records, never a route for new approvals.
HISTORICAL=[('Crewcendo', 'F1', '030da053395980ee0d0c160b700b7baf98c6635045592d8389e14b60b6f6b530'), ('Crewcendo', 'F2', '5fe9bb487ff74895399151709c22659bc719713954b07804870cf955d0c60a54'), ('Crewcendo', 'F3', '057f93fb052cf49d954c197c60c5af8579b4bbffb9362529d4f7b994afaa697e'), ('Crewcendo', 'F4', '96e440ed7fb09cdd6016bea0ed0fe3a1c65a1a4f642a21e78ca074e0c72f3925'), ('Crewcendo', 'F5', '08c256b590093f932948ba214862aacaa6fd1e73839a80ef72cd39697148e012'), ('Crewcendo', 'F6', '9cff23a7566ad0cc95a99eec4be33734877e8611c5a6f266f6f317832c9d20fc'), ('Crewcendo', 'F7', 'e1a965ecc27c1ced259138eb429387635a11261c219959be5a94ab2591672f88'), ('Crewcendo', 'F8', '2b831bf15c45687563f8cb1f366b907d8b9baf0d23540ec851ff18eccaeeb16f')]
MARK=b'<!doctype html><!-- Crewcendo product view 1 -->'
def require(ok,why):
    if not ok:raise ValueError(why)
def text(s):
    require(isinstance(s,str) and 0<len(s.strip())<=2000,'Expected nonempty plan text')
    return s
def starter():
    return dict(goal='Define the product outcome with the owner.',target='M1',milestones=[
        dict(id='M1',name='First usable version',exit='Agree the acceptance test with the owner.',date='',status='Draft')],
        features=[dict(id='F1',name='First user outcome',area='Getting started',story='Describe who benefits and why.',proof='Define observable evidence.',owner='Unassigned',milestone='M1',depends=[],tasks=[],state='Draft',evidence='',next='Replace this draft and connect the backlog.')])
def initialize(root):
    folder=root/'specs'
    require(not folder.is_symlink(),'Linked specs refused')
    folder.mkdir(exist_ok=True)
    path=root/PLAN
    require(not path.is_symlink(),'Linked plan refused')
    if not path.exists():
        with path.open('x',encoding='utf8') as out:json.dump(starter(),out,indent=2)
def snapshot(root):
    require(not (root/'specs').is_symlink(),'Unsafe specs path')
    if not any((root/'specs').glob('*/tasks.md')):
        return {'features':{},'revision':'no backlog'}
    raw=render.generate(root)
    return json.loads(raw.split(b'id="snapshot">')[1].split(b'</script>')[0])
def model(root):
    snap=snapshot(root)
    require((root/PLAN).exists(),'Missing product plan')
    plan=json.loads(render.read(root/PLAN))
    ms,fs=plan['milestones'],plan['features']
    text(plan['goal'])
    def table(rows):
        require(isinstance(rows,list) and 0<len(rows)<=500,'Expected 1–500 rows')
        out={}
        for row in rows:
            key=text(row['id'])
            require(re.fullmatch('[A-Z][A-Z0-9_-]{0,31}',key) and key not in out,'Invalid or duplicate ID '+key)
            text(row['name']);out[key]=row
        return out
    stages=table(ms);entries=table(fs)
    require(plan['target'] in stages,'Unknown target')
    for m in ms:
        text(m['exit'])
        require(m['status'] in ('Delivered','Current','Proposed','Paused','Draft'),'Unknown milestone status')
        if m['date']!='':datetime.date.fromisoformat(text(m['date']))
    tasks={folder+'/'+k:t for folder,feature in snap['features'].items() for k,t in feature['tasks'].items()}
    assigned=set()
    for f in fs:
        for k in ['area','story','proof','owner','next']:text(f[k])
        require(f['milestone'] in stages,'Unknown milestone')
        require(f['state'] in ('Accepted','Track','Proposed','Paused','Draft','Review','Blocked'),'Unknown feature state')
        require(isinstance(f['evidence'],str),'Invalid evidence')
        if f['state']=='Accepted':
            text(f['evidence'])
            require((root.name,f['id'],gate.stable(f)) in HISTORICAL,'New acceptance requires a verified closure record')

        refs=f['tasks']
        require(isinstance(refs,list) and isinstance(f['depends'],list),'Expected lists')
        selected={}
        for ref in refs:
            text(ref)
            group={k:t for k,t in tasks.items() if k==ref or k.startswith(ref+'/')}
            require(group,'Unresolved task or backlog '+ref)
            require(not set(group).intersection(assigned),'Duplicate task allocation '+ref)
            assigned.update(group);selected.update(group)
        f['work']=[dict(ref=k,goal=t['goal'],owner=t['owner'],status=t['status'],checked=t['checked'],next=t['next'],last=(t['notes'] or [''])[-1]) for k,t in selected.items()]
        f['done']=sum(t['checked'] for t in selected.values())
        f['holds']=any(t['status'] in ('Blocked','Hold') for t in selected.values())
    visited=set()
    def visit(key,stack):
        require(key in entries and key not in stack,'Unknown or cyclic dependency '+key)
        if key in visited:return
        f=entries[key]
        for dep in f['depends']:
            visit(dep,stack+[key])
            require(list(stages).index(entries[dep]['milestone'])<=list(stages).index(f['milestone']),'Later milestone dependency')
        state=f['state']
        f['waiting']=[n for n in f['depends'] if entries[n]['status']!='Accepted' and not (entries[n]['work'] and entries[n]['done']==len(entries[n]['work']) and not entries[n]['holds'])]
        f['gate']='Historical decision' if state=='Accepted' else 'Outside active scope'
        if state=='Track':
            f['gate']=gate.inspect(root,f)
            state=('Blocked' if f['holds'] else 'Waiting' if f['waiting'] else
                   'Review' if f['work'] and f['done']==len(f['work']) else
                   'Active' if f['done'] or any(t['status']=='Progress' for t in f['work']) else 'Open')
        if f['gate'] in ('Inputs changed','Invalid evidence','Open blockers') or f['gate'].startswith('Check '):state='Blocked'
        if f['gate']=='Verified':
            if any(entries[n]['status']!='Accepted' for n in f['depends']):f['gate']='Prerequisite acceptance missing'
            else:state='Accepted'
        f['status']=state
        visited.add(key)
    for key in entries:visit(key,[])
    for m in ms:
        group=[r for r in fs if r['milestone']==m['id']]
        require(group,'Empty milestone '+m['id'])
        if m['status']=='Delivered' and not all(f['status']=='Accepted' for f in group):m['status']='Recheck'
    plan.update(project=root.name,revision=snap['revision'],unmapped=sorted(set(tasks)-assigned))
    plan['version']=hashlib.sha256(json.dumps(plan,ensure_ascii=False).encode()).hexdigest()[:12]
    return plan
def encode(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('&','\\u0026')
def pages(root,originals):
    plan=model(root)
    data=encode(plan)
    graph=(HERE/'dependencies.html').read_text(encoding='utf8')
    code=graph.split('<script>')[1].split('</script>')[0]
    permission="'sha256-"+base64.b64encode(hashlib.sha256(code.encode()).digest()).decode()+"'"
    fields='id name state status story next owner depends waiting done'.split()
    features=[dict({k:f[k] for k in fields},total=len(f['work'])) for f in plan['features']]
    graph=graph.replace('GRAPH_DATA',encode(dict(features=features,version=plan['version'])))
    template=(HERE/'product.html').read_text(encoding='utf8')
    code=template.split('<script>')[1].split('</script>')[0]
    template=template.replace('DIGEST',base64.b64encode(hashlib.sha256(code.encode()).digest()).decode())
    template=template.replace("script-src ","script-src "+permission+" ")
    result={name:template.replace('STARTVIEW',mode).replace('PAGENAME',title).replace('PAYLOAD',data).replace('GRAPH_SLOT',graph,1).encode()
        for name,mode,title in [('feature-map.html','features','Feature map'),('roadmap.html','roadmap','Roadmap')]}
    for rel in gate.DOCS:
        path=root/rel
        require(not path.is_symlink(),'Linked narrative refused')
        if not path.exists():continue
        old=path.read_bytes()
        if gate.BEGIN not in old and gate.END not in old:continue
        require(old.count(gate.BEGIN)==old.count(gate.END)==1 and old.index(gate.BEGIN)<old.index(gate.END),'Invalid graph boundaries')
        before,rest=old.split(gate.BEGIN)
        require(('script-src '+permission).encode() in before,'Review graph script permission in '+rel)
        originals[path]=old
        result[path.name]=before+gate.BEGIN+graph.encode()+gate.END+rest.split(gate.END)[1]
    return result
def refresh(root,check=False,init=False):
    root=root.resolve(strict=True)
    if init:initialize(root)
    docs=root/'docs'
    require(not docs.is_symlink(),'Linked docs refused')
    originals={}
    content=pages(root,originals)
    pending=[]
    for name,page in content.items():
        f=docs/name
        require(not f.is_symlink(),'Linked map refused')
        if f.exists():
            old=f.read_bytes()
            if old==page:continue
            if f not in originals:
                require(old.startswith(MARK),'Preserve existing document '+name)
                if init:continue
        require(not check,'Missing or stale '+name)
        pending.append((f,page))
    for f,page in pending:
        docs.mkdir(exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=docs,delete=False) as tmp:tmp.write(page)
        try:
            if f in originals:
                require(not f.is_symlink() and f.read_bytes()==originals[f],'Concurrent edit in '+f.name)
                os.chmod(tmp.name,f.stat().st_mode & 0o777)
            os.replace(tmp.name,f)
        finally:Path(tmp.name).unlink(missing_ok=True)
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('root',type=Path)
    cli.add_argument('--check',action='store_true')
    cli.add_argument('--with-tasks',action='store_true')
    args=cli.parse_args()
    root=args.root.resolve(strict=True)
    if args.with_tasks and (any((root/'specs').glob('*/tasks.md')) or not (root/PLAN).exists()):render.save(root,render.generate(root),args.check)
    if not args.with_tasks or (root/PLAN).exists() or (root/'docs/feature-map.html').exists():
        refresh(root,args.check)
        print('Product views current · '+root.name)
