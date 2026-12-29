"""Offline Spec Kit task maps. Only read Markdown and handoff data."""
import argparse,base64,hashlib,json,os,re,sys,tempfile,html
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from events import apply_events

def read(path):
    if path.resolve()!=path or path.is_symlink():
        raise ValueError('Unsafe source path')
    if not path.exists(): return ''
    if not path.is_file() or path.stat().st_size>4000000:
        raise ValueError('Invalid input file')
    return path.read_text(encoding='utf8')

def parse(src):
    tasks={}; phases={}; phase='P0'; title='General'; headers=[]; current=None
    def add(k,goal,owner='Unassigned',deps='',status='Open',notes=None):
        nonlocal current
        if k in tasks: raise ValueError('Duplicate ID '+k)
        if status!='Gate': phases[phase]=title
        refs=[] if deps.strip() in ('None','none','-','—','') else [x.strip() for x in deps.split(',')]
        short=re.sub(r'\[[^]]+\]\s*|[`*]','',goal).strip() or goal
        current=tasks[k]=dict(id=k,goal=goal,title=short[:34]+('…' if len(short)>34 else ''),
            owner=owner,deps=refs,status=status,notes=notes or [],phase='Gate' if status=='Gate' else phase,
            checked=status=='Checked',area='',refs=title,line=i,next='')
    for i,line in enumerate(src.splitlines(),1):
        if line.startswith('## '):
            title=line[3:].strip()
            phase='P'+str(len(phases)+1); current=None; headers=[]
            continue
        gate=re.match(r'^- (D\d+): (.*)',line)
        if gate:
            add(*gate.groups(),status='Gate');continue
        if line.startswith('|'):
            row=[v.strip() for v in line.strip('| ').split('|')]
            if not headers: headers=row;continue
            if headers[0]=='Phase' or re.match(r'^:?-+',row[0]):continue
            fields=dict(zip(headers,row))
            key=fields.get('ID',fields.get('Task',fields.get('Requirement',row[0])))
            if not re.fullmatch('[A-Z]+[0-9]+',key):key='L'+str(i)
            result=fields.get('Result','')
            state='Checked' if result=='Complete' else 'Open' if result.startswith('Pending') else 'Progress'
            goal=fields.get('Work',fields.get('Implementation and check',fields.get('Evidence',row[1])))
            add(key,goal,fields.get('Owner','Unassigned'),fields.get('Depends on',''),state,[' · '.join(row)])
            continue
        m=re.match(r'^[-*] \[([xX ])\] (.+)',line)
        if m:
            mark,body=m.groups(); state='Checked' if mark!=' ' else 'Open'
            key='L'+str(i); owner='Unassigned'; deps=''
            parts=body.split(' | ')
            if len(parts)==7:
                key,owner,deps,ref,effort,gate,body=parts
                body+=f' · {ref} · {effort} points · {gate}'
            else:
                label=re.match(r'^([A-Z]+\d+[a-z]?)\s+(.*)',body)
                if label:key,body=label.groups()
                links=re.search(r'\[Depends: ([^]]+)\]',body)
                if links:deps=links[1];body=body.replace(links[0],'').strip()
            add(key,body,owner,deps,state)
        elif current and line.startswith('  - '):
            item=line[4:].replace('**','')
            if item.startswith('Next:'):current['next']=item[5:].strip()
            elif item.startswith('Owner:'):current['owner']=item[6:].strip()
            elif item.startswith('Title:'):current['title']=item[6:].strip()
            else:
                current['notes'].append(item)
                if not current['checked']:
                    if item.startswith('Blocked:'):current['status']='Blocked'
                    elif item.startswith('Hold:'):current['status']='Hold'
                    elif current['status']=='Open':current['status']='Progress'
    seen=set()
    def visit(k,path):
        if k in seen:return
        if k not in tasks or k in path:raise ValueError('Invalid dependencies '+str(path+[k]))
        if len(set(tasks[k]['deps']))!=len(tasks[k]['deps']):raise ValueError('Repeated dependency '+k)
        for d in tasks[k]['deps']:visit(d,path+[k])
        seen.add(k)
    for k,t in tasks.items():
        visit(k,[])
        if t['checked']:
            t['notes'].insert(0,'Source marked complete. Independent acceptance is separate.')
            t['next']='Confirm evidence before relying on this result.'
        elif not t['next']:
            t['next']='Check the source and outstanding evidence.' if t['notes'] else t['goal']
    if not phases:raise ValueError('No supported task rows')
    return dict(tasks=tasks,phases=phases,checkpoint='Local IDs are scoped to this feature. Gate descriptions preserve external prerequisites. Missing links do not imply readiness.')

def generate(root):
    features={}; sha=hashlib.sha256()
    if (root/'specs').resolve()!=root/'specs':raise ValueError('Unsafe specs path')
    for d in sorted((root/'specs').iterdir()):
        if d.is_symlink():raise ValueError('Linked feature directory')
        if not d.is_dir():continue
        if not (d/'tasks.md').exists():
            if (d/'handoffs.jsonl').exists() or (d/'tasks.md').is_symlink():raise ValueError('Missing source '+d.name)
            continue
        try:
            src=read(d/'tasks.md'); events=read(d/'handoffs.jsonl')
            data=parse(src);apply_events(data,events)
        except Exception as exc:raise ValueError(d.name+' / '+str(exc)) from exc
        sha.update(json.dumps([d.name,src,events]).encode())
        features[d.name]=data
    if not features: raise ValueError('No feature backlogs')
    page=Path(__file__).with_name('map.html').read_text()
    js=page.split('<script>')[1].split('</script>')[0]
    digest=base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
    raw=json.dumps(dict(features=features,revision=sha.hexdigest()[:12],project=root.name),ensure_ascii=False,separators=(',',':'))
    return page.replace('HASHVALUE',digest).replace('TASKDATA',raw.replace('<','\\u003c').replace('&','\\u0026')).encode()

def save(root,content,check):
    target=root/'docs/task-map.html'
    if target.resolve()!=target or target.is_symlink():raise ValueError('Unsafe output')
    if target.exists() and target.read_bytes()==content:return
    if check:raise ValueError('Task map stale')
    target.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as f:
        f.write(content)
    try:os.replace(f.name,target)
    finally:Path(f.name).unlink(missing_ok=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    root=args.root.resolve(strict=True)
    save(root,generate(root),args.check)
    print('Task map current · '+root.name)
