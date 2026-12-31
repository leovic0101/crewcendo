"""Read-only audit of the local build and historical participant receipts."""
from pathlib import Path
import json,sys,hashlib
if not __debug__:raise RuntimeError('assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import setup2113 as s
sys.path.insert(0,str(s.BASE/'bin'))
import controller as c
p,=list((s.BASE/'private').iterdir())
def get(n):return json.loads((p/(n+'.json')).read_bytes())
start=get('start');review=get('review');scope=get('scope')
assert start['run']==review['run']==p.name and review['state']=='pending human review'
assert start['build']==c.sha((c.B/'files.json').read_bytes())
for file,h in json.loads((c.B/'files.json').read_bytes()).items():assert c.sha((c.B/file).read_bytes())==h
sources={}
for path,h in json.loads((c.B/'inputs.json').read_bytes()).items():
 file=Path(path)
 if file==c.D/'tasks.md' and c.sha(file.read_bytes())!=h:file=here/'initial-tasks.md'
 assert c.sha(file.read_bytes())==h,file
 sources[path]=file.read_text()
route=review['route']
assert c.permit.valid(route) and route[-2:]==['Sentinel','Compass']
prior=start['revision'];journal=b'';done={};tokens=set()
for i,role in enumerate(route):
 g=get('grant'+str(i));a=get('answer'+str(i))
 assert g['route']==route[:i+1] and g['role']==role==a['role'] and g['receipts']==g['index']==i
 assert g['tools']==[] and g['model']==start['model'] and g['build']==start['build'] and g['run']==p.name
 assert g['token'] not in tokens and g['input']==c.sha(c.brief(sources,role,done,scope).encode())
 tokens.add(g['token'])
 assert c.sha(a['text'].encode())==a['sha']
 if role=='Compass':assert c.route_choice(a['text'],done)==(route[i+1] if i+1<len(route) else 'Owner')
 else:done[role]=a['text']
 if i+1==len(route):break
 r=get('receipt'+str(i));e=r['event'];page=(p/f'map{i}.html').read_bytes()
 assert r['prior']==prior and r['revision']!=prior and c.sha(page)==r['page']
 snap=json.loads(page.split(b'id="snapshot">')[1].split(b'</script>')[0])
 assert snap['revision']==r['revision'] and e['evidence'] in snap['features']['001-flight']['tasks']['T001']['notes'][-1]
 assert (e['from'],e['to'])==(role,route[i+1]) and a['sha'][:16] in e['evidence']
 journal+=(json.dumps(e,ensure_ascii=False)+'\n').encode()
 assert c.sha(journal)==r['journal'] and a['time']<=r['confirmed']<=get('answer'+str(i+1))['time']
 prior=r['revision']
assert review['revision']==prior and review['summary']==a['text'] and c.J.read_bytes().startswith(journal)
assert c.candidate(done['Forge'])==(p/'engine.js').read_bytes() and c.sha(c.candidate(done['Forge']))==review['digest']
print('PASS',start['model'],len(tokens),'requests',len(tokens)-1,'receipts',review['digest'])
