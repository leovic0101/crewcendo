"""Check original snapshots and grants without changing the review."""
import sys,json,hashlib,datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import controller as c,setup219 as setup
def audit(path):
    root=setup.BASE/'private'
    get=lambda n:json.loads((root/(n+'.json')).read_text())
    start=get('start')
    review=get('review')
    assert start['run']==review['run'] and review['state']=='pending human review'
    assert start['build']==c.sha((setup.BASE/'bin/files.json').read_bytes())
    assert json.loads((setup.BASE/'bin/inputs.json').read_text())==setup.sources()
    data={p:Path(p).read_text() for p in setup.sources()}
    files=[json.loads(line) for line in (path/'observed.log').read_text().splitlines()]
    assert len(files)==12
    pages=[x for x in files if x['file']=='task-map.html']
    journals=[x for x in files if x['file']=='handoffs.jsonl']
    assert len(pages)==len(journals)==5
    assert pages[0]['revision']==start['revision']
    journal=c.J.read_bytes().splitlines(keepends=True)
    assert len(journal)==4
    answers=[];rows=[];tokens=set()
    for i,role in enumerate(c.ROUTE):
        g=get('grant%d'%i);a=get('answer%d'%i)
        assert g['role']==a['role']==role and g['run']==start['run'] and g['model']==start['model'] and g['tools']==[]
        assert g['receipts']==g['index']==i and g['input']==c.sha(c.brief(data,i,answers).encode())
        assert g['token'] not in tokens and c.sha(a['text'].encode())==a['sha']
        tokens.add(g['token']);answers.append(a['text'])
        if i==4:break
        rec=get('receipt%d'%i);event=json.loads(journal[i])
        assert rec['event']==event and event['from']==role and event['to']==c.ROUTE[i+1] and a['sha'][:16] in event['evidence']
        assert rec['prior']==pages[i]['revision'] and rec['revision']==pages[i+1]['revision']
        assert a['time']<=rec['written']<=rec['confirmed']<get('answer%d'%(i+1))['time']
        raw=(path/('capture-'+rec['revision']+'.html')).read_bytes()
        assert c.sha(raw)==rec['page'] and rec['page'][:16]==pages[i+1]['sha']
        assert c.sha(b''.join(journal[:i+1]))==rec['journal'] and rec['journal'][:16]==journals[i+1]['sha']
        assert pages[i+1]['notes']==pages[0]['notes']+i+1 and pages[i+1]['hold']=='Hold'
        assert files[4+i*2:6+i*2]==[journals[i+1],pages[i+1]]
        rows.append(rec)
    assert len({p['revision'] for p in pages})==5 and c.sha(c.MAP.read_bytes())==rows[-1]['page']
    assert review['summary']==answers[-1] and review['revision']==rows[-1]['revision']
    return start,rows,answers
if __name__=='__main__':
    root=Path(sys.argv[1])
    start,rows,answers=audit(root)
    print('PASS',start['model'],[r['revision'] for r in rows])
