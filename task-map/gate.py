"""Feature closure checks. Never execute project-supplied commands or grant approval."""
import hashlib,json,re
from pathlib import Path
CHECKS=('tests','validation','security','documentation')
DOCS=('docs/executive-summary.html','docs/architecture-and-design.html')
def digest(b):return hashlib.sha256(b).hexdigest()
def stable(obj):return digest(json.dumps(obj,sort_keys=True,ensure_ascii=False).encode())
def filehash(root,rel):
    if not isinstance(rel,str) or not rel or rel.startswith('/') or set(rel.split('/')) & {'','.','..'}:
        raise ValueError('Expected a project-relative file')
    p=root/rel
    if p.resolve()!=p or not p.is_file() or p.stat().st_size>16000000 or p.stat().st_size==0:
        raise ValueError('Missing or unsafe file '+rel)
    return digest(p.read_bytes())
BEGIN=b'<!-- crewcendo:dependencies -->'
END=b'<!-- /crewcendo:dependencies -->'
def authored(root,k):
    result=filehash(root,k)
    if k not in DOCS:return result
    data=(root/k).read_bytes()
    if BEGIN not in data:return result
    # Generated status is checked separately to avoid a circular approval digest.
    return digest(data.split(BEGIN)[0]+BEGIN+END+data.split(END)[-1])
def basis(root,f):
    paths=f.get('files',[])
    if not isinstance(paths,list) or not paths or not all(isinstance(k,str) for k in paths):
        raise ValueError('List the implementation and test files in files')
    return stable(dict(feature={k:v for k,v in f.items() if k not in ('status','gate','waiting','closure')},
                       files={k:authored(root,k) for k in sorted(set(paths+list(DOCS)))}))
def inspect(root,f):
    path='specs/closure/'+f['id']+'.json'
    try:
        if f['holds'] or f['waiting']:return 'Waiting for prerequisites'
        if not f['work'] or f['done']!=len(f['work']):return 'Tasks incomplete'
        if not (root/path).exists():return 'Evidence required'
        filehash(root,path)
        record=json.loads((root/path).read_text())
        if not isinstance(record,dict):return 'Invalid evidence'
        if record['basis']!=basis(root,f):return 'Inputs changed'
        for name in CHECKS:
            item=record[name]
            if item['result']!='pass' or not item['reviewer'].strip() or not item['summary'].strip() or filehash(root,item['path'])!=item['sha256']:
                return 'Check '+name
        if record.get('blockers')!=[]:return 'Open blockers'
        owner=record.get('acceptance')
        if owner is None:return 'Ready for owner'
        if owner['result']!='accepted' or owner['basis']!=record['basis'] or not owner['by'].strip() or owner['sha256']!=filehash(root,owner['path']):
            return 'Check acceptance'
        if not owner['path'].startswith('docs/decisions/'):return 'Check acceptance'
        decision=(root/owner['path']).read_text(encoding='utf8')
        if record['basis'] not in decision or f['id'] not in decision:return 'Check acceptance'
        return 'Verified'
    except (KeyError,ValueError,AttributeError,OSError,TypeError):return 'Invalid evidence'
