"""Offline replay of the original pilot. No Copilot calls or approval writes."""
import sys,json
from pathlib import Path
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.15-1504'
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
    check(start['run']==r.name and c.sha(c.read(B/'files.json'))==start['build']=='706fc145acdce25e25f7e9e3353a8622450212c33e168f5b2269541809b8f868')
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
    m=get('measurements')
    control,=[k for k,x in m['results'].items() if x['sha256']==c.sha(source)]
    other='B' if control=='A' else 'A'
    runner.verify(m,control)
    replay,original=runner.execute(source,m['command'])
    runner.verify(replay,original)
    for k in ('suite','worker','command','preflight'):check(m[k]==replay[k])
    for label in m['results']:
        x=m['results'][label]
        y,=[v for v in replay['results'].values() if v['sha256']==x['sha256']]
        check(dict(x,ms=0)==dict(y,ms=0))
    done={};revs=[];tokens=set()
    prior=start['revision']
    journal=c.read(c.J).splitlines(keepends=True)
    for i,role in enumerate(permit.ROUTE):
        g=get('grant%d'%i);a=get('answer%d'%i)
        if i in (5,6):done['receipts']=revs.copy()
        prompt=c.brief(data,role,done,scope)
        check(g['input']==c.sha(prompt.encode()) and g['model']==start['model'] and g['build']==start['build'])
        check(g['token'] not in tokens and g['tools']==[] and g['index']==g['receipts']==i and g['route']==permit.ROUTE[:i+1])
        tokens.add(g['token'])
        check(g['run']==r.name and a['role']==role==g['role'] and c.sha(a['text'].encode())==a['sha'])
        if i in (1,3):check(scope['objective'] not in prompt and '"unchanged"' not in prompt and '"prior"' not in prompt)
        if i==1:
            check(a['text']==m['command'])
            done['observations']=m
        if i==3:
            check(a['text'].splitlines()[0]=='PASS '+control+' FAIL '+other)
            done.update(diagnosis=a['text'],unchanged=control)
        if i==5:
            check(a['text'].startswith('REVIEW\n'))
            done['Sentinel']=a['text']
        if i==6:break
        rec=get('receipt%d'%i);e=rec['event']
        check(e['from']==role and e['to']==permit.ROUTE[i+1] and e['evidence'].endswith(a['sha'][:16]))
        j,=[n for n,line in enumerate(journal) if json.loads(line)==e]
        check(c.sha(b''.join(journal[:j+1]))==rec['journal'])
        page=c.read(r/('map%d.html'%i))
        check(rec['page']==c.sha(page) and rec['prior']==prior and e['evidence'].encode() in page)
        prior=rec['revision'];revs.append(prior)
        check(prior==json.loads(page.split(b'id="snapshot">')[1].split(b'</script>')[0])['revision'])
    review=get('review')
    check(review['state']=='pending human review' and review['revision']==prior and review['route']==permit.ROUTE and len(set(revs))==6)
    check(review['digest']==c.sha(c.read(r/'measurements.json')) and review['summary'].startswith(a['text']))
    print('Verified',r.name[:12],start['model'],control,'unchanged',other,'negative',revs)
if __name__=='__main__':audit()
