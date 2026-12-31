"""Offline replay of the original pilot. No Copilot calls or approval writes."""
import sys,json
from pathlib import Path
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.16-1603'
B=H/'bin'
V=Path(__file__).resolve().parent
sys.path.insert(0,str(B))
import controller as c,runner,permit
def check(x):
    if not x:raise ValueError('evidence mismatch')
def audit():
    r,=list((H/'private').iterdir())
    def get(name):return json.loads(c.read(r/(name+'.json')))
    start=get('start');scope=get('scope')
    check(start['run']==r.name and c.sha(c.read(B/'files.json'))==start['build']=='400b809fcfe22420f5e1a1868f6dcc24a2f3f27b168ba040c8caf8d1dacd2348')
    for k,h in json.loads(c.read(B/'files.json')).items():
        check(c.sha(c.read(B/k))==h)
        if (V/k).exists():check(c.sha(c.read(V/k))==h)
    data={}
    for name,h in json.loads(c.read(B/'inputs.json')).items():
        p=Path(name)
        b=c.read(p)
        if p==c.D/'tasks.md':b=b.replace(b'[x] T001',b'[ ] T001',1)
        check(c.sha(b)==h)
        data[name]=b.decode()
    source=data[str(c.Q/'engine.js')].encode()
    check(start['run']=='653ea1b080ce380baf37bb6e50ec4d80b2fa0bc0fdd8c6ddb4aa29476ed8b06a')
    baseline=get('baseline')
    basekey,=[k for k,x in baseline['results'].items() if x['sha256']==c.sha(source)]
    runner.verify(baseline,basekey)
    patch=get('answer1')['text']
    fixed=runner.repair(runner.defect(source),patch)
    check(fixed==source==c.read(r/'candidate.js'))
    m=get('measurements')
    for k in ('worker','suite','preflight'):check(baseline[k]==m[k])
    for label,x in baseline['results'].items():
        y,=[v for v in m['results'].values() if v['sha256']==x['sha256']]
        check(dict(x,ms=0)==dict(y,ms=0))

    control,=[k for k,x in m['results'].items() if x['sha256']==c.sha(source)]
    other='B' if control=='A' else 'A'
    runner.verify(m,control)
    replay,original=runner.execute(source,m['command'],fixed)
    runner.verify(replay,original)
    for k in ('suite','worker','command','preflight'):check(m[k]==replay[k])
    for label in m['results']:
        x=m['results'][label]
        y,=[v for v in replay['results'].values() if v['sha256']==x['sha256']]
        check(dict(x,ms=0)==dict(y,ms=0))
    done=c.initial(source,baseline);revs=[];tokens=set()
    prior=start['revision']
    journal=c.read(c.J).splitlines(keepends=True)
    for i,role in enumerate(permit.ROUTE):
        g=get('grant%d'%i);a=get('answer%d'%i)
        if i in (7,8):done['receipts']=revs.copy()
        prompt=c.brief(data,role,done,scope)
        check(g['input']==c.sha(prompt.encode()) and g['model']==start['model'] and g['build']==start['build'])
        check(g['token'] not in tokens and g['tools']==[] and g['index']==g['receipts']==i and g['route']==permit.ROUTE[:i+1])
        tokens.add(g['token'])
        check(g['run']==r.name and a['role']==role==g['role'] and c.sha(a['text'].encode())==a['sha'])
        if i in (3,5):check(scope['objective'] not in prompt and '"patch"' not in prompt and 'normalized.length' not in prompt and '"prior"' not in prompt)
        if i==1:done['patch']=patch
        if i==3:
            check(a['text']==m['command'])
            done['observations']=m
        if i==5:
            check(a['text'].splitlines()[0]=='PASS '+control+' FAIL '+other)
            done.update(diagnosis=a['text'],repaired=control,linkage=c.linkage(data,m,fixed,control))
        if i==7:
            check(a['text'].startswith('REVIEW\n'))
            done['Sentinel']=a['text']
        if i==8:break
        rec=get('receipt%d'%i);e=rec['event']
        check(e['from']==role and e['to']==permit.ROUTE[i+1] and e['evidence'].endswith(a['sha'][:16]))
        j,=[n for n,line in enumerate(journal) if json.loads(line)==e]
        check(c.sha(b''.join(journal[:j+1]))==rec['journal'])
        page=c.read(r/('map%d.html'%i))
        check(rec['page']==c.sha(page) and rec['prior']==prior and e['evidence'].encode() in page)
        prior=rec['revision'];revs.append(prior)
        check(prior==json.loads(page.split(b'id="snapshot">')[1].split(b'</script>')[0])['revision'])
    review=get('review')
    check(review['state']=='pending human review' and review['revision']==prior and review['route']==permit.ROUTE and len(set(revs))==8)
    check(review['digest']==c.sha(c.read(r/'measurements.json')) and review['summary'].startswith(a['text']))
    print('Verified',r.name[:12],start['model'],control,'repaired',other,'defective',revs)
if __name__=='__main__':audit()
