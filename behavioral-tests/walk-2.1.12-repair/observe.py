from pathlib import Path
import time,hashlib,json,datetime
root=Path('/Volumes/dev/development/forgemind')
spec=root/'specs/001-local-print'
files=[spec/'tasks.md',spec/'plan.md',spec/'handoffs.jsonl',root/'docs/task-map.html']
last={}
for i in range(7200):
 for p in files:
  stat=p.stat().st_mtime_ns if p.exists() else 0
  if last.get(p)==stat:continue
  last[p]=stat
  raw=p.read_bytes() if stat else b''
  item=dict(time=datetime.datetime.now().isoformat(timespec='milliseconds'),file=p.name,sha=hashlib.sha256(raw).hexdigest()[:16])
  try:
   if p.suffix=='.jsonl':item['events']=[[x['task'],x['from'],x['to']] for x in map(json.loads,filter(None,raw.splitlines()))]
   if p.suffix=='.html':
    data=json.loads(raw.split(b'id="snapshot">')[1].split(b'</script>')[0])
    item.update(revision=data['revision'],notes=len(data['tasks']['M0-04']['notes']),hold=data['tasks']['M0-02']['status'])
    Path('capture-'+data['revision']+'.html').write_bytes(raw)
  except Exception:item['invalid']=True
  print(json.dumps(item),flush=True)
 time.sleep(.15)
