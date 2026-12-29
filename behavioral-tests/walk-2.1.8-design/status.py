import json,sys
from pathlib import Path
for file in sorted((Path(sys.argv[1])/'records').glob('*.jsonl'),key=lambda x:x.stat().st_mtime):
 rows=list(map(json.loads,file.read_text().splitlines()))
 print(file.stem,rows[0]['mode'],[(r['role'],r['authorization']['stage']) for r in rows if r['event']=='generation'],rows[-1]['event'],rows[-1].get('reason',''))
