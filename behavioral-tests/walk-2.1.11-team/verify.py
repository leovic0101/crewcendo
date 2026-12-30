"""Audit the sealed route against the privately observed pages and starting files."""
from pathlib import Path
import sys,json,datetime
sys.path.insert(0,str(Path(__file__).resolve().parent))
import controller as c,setup2111 as setup,permit
def verify(folder):
    def get(n):return json.loads((c.STATE/(n+'.json')).read_text())
    pins=json.loads((c.B/'inputs.json').read_text())
    data={}
    for p,h in pins.items():
        raw=(folder/'sources'/h).read_bytes()
        assert c.sha(raw)==h
        data[p]=raw.decode()
    start=get('start');review=get('review')
    assert start['run']==review['run'] and review['state']=='pending human review'
    assert start['build']==c.sha((c.B/'files.json').read_bytes())
    for name,h in json.loads((c.B/'files.json').read_text()).items():assert c.sha((c.B/name).read_bytes())==h
    obs=[json.loads(line) for line in (folder/'observed.log').read_text().splitlines()]
    route=review['route'];count=len(route)-1
    assert permit.valid(route) and route[-2:]==['Sentinel','Compass']
    assert len(obs)==4+count*2 and obs[3]['revision']==start['revision']
    journal=(folder/'before.jsonl').read_bytes()
    assert c.sha(journal)[:16]==obs[2]['sha']
    scope=get('scope')
    assert scope['id']==start['task']
    baseline=json.loads((folder/('capture-'+start['revision']+'.html')).read_bytes().split(b'id="snapshot">')[1].split(b'</script>')[0])
    assert c.eligible(baseline,start['task'])=={k:v for k,v in scope.items() if k!='objective'}
    answers=[];done={};tokens=set();rows=[]
    for i,r in enumerate(route):
        g=get('grant%d'%i);a=get('answer%d'%i)
        text=a['text']
        assert g['task']==scope['id']
        assert g['run']==start['run'] and g['build']==start['build'] and g['model']==start['model']
        assert g['tools']==[] and g['role']==a['role']==r and g['receipts']==g['index']==i and g['route']==route[:i+1]
        assert g['token'] not in tokens and c.sha(text.encode())==a['sha']
        assert c.sha(c.brief(data,r,done,scope).encode())==g['input']
        tokens.add(g['token']);answers.append(a)
        if r=='Compass':assert c.route_choice(text,done)==(route[i+1] if i<count else 'Owner')
        else:
            done[r]=text
        if i==count:break
        row=get('receipt%d'%i);e=row['event']
        assert e['task']==scope['id'] and row['page']==c.sha((c.STATE/('map%d.html'%i)).read_bytes())
        assert e['from']==r and e['to']==route[i+1] and a['sha'][:16] in e['evidence']
        prior,o,p=obs[3+2*i:6+2*i]
        journal+=(json.dumps(e,ensure_ascii=False)+'\n').encode()
        assert row['journal']==c.sha(journal) and row['journal'][:16]==o['sha']
        assert row['prior']==prior['revision'] and row['revision']==p['revision']
        assert p['notes']==prior['notes']+1 and p['hold']=='Hold'
        assert row['page']==c.sha((folder/('capture-'+p['revision']+'.html')).read_bytes()) and row['page'][:16]==p['sha']
        assert a['time']<=row['written']<=row['confirmed']<get('answer%d'%(i+1))['time']
        assert datetime.datetime.fromisoformat(row['confirmed']).timestamp()<=get('grant%d'%(i+1))['expires']/1e9-3+.002
        rows.append(row)
    assert len(set(o['revision'] for o in obs if 'revision' in o))==len(route)
    assert review['summary']==answers[-1]['text'] and review['revision']==rows[-1]['revision']
    assert c.J.read_bytes().startswith(journal)
    return start,review,answers,rows
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    # Historical replay uses the original logical paths only for reconstructing
    # prompts from preserved bytes. This cannot authorize a live request.
    folder=Path(sys.argv[1]).resolve(strict=True)
    previous=setup.BASE.with_name('Walk-Copilot-2.1.11-1102')
    base=previous if folder.parent==previous/'observations' else setup.BASE
    if base==previous:c.S=c.F.parent/'shared-copilot'
    c.B=base/'bin';c.STATE=base/'private'/folder.name
    start,review,answers,rows=verify(Path(sys.argv[1]))
    print('PASS',start['model'],review['route'],len(rows),'unique handoff receipts')
