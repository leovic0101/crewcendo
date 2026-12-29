from pathlib import Path
import sys,os,json
base=Path(sys.argv[1]);os.chdir(base/'bin');sys.path.insert(0,os.getcwd())
import flow as f
for file in (Path(sys.argv[2])/'records').glob('*'):
 rows=list(map(json.loads,file.read_text().splitlines()))
 if rows[0]['mode']!='live':continue
 a=[r['answer'] for r in rows if r['event']=='response']
 for i in range(min(len(a)+1,6)):
    body=f.request(f.g.read_policy(),i,a[:i],rows[0]['model'])
    assert len(f.g.encode(body))<50000;print(i,len(f.g.encode(body)),len(f.g.encode(a[i])) if len(a)>i else '-')
