import json,sys
from pathlib import Path
for file in sorted((Path(sys.argv[1])/'records').glob('*.jsonl')):
 rows=list(map(json.loads,file.read_text().splitlines()))
 if rows[0]['mode']!='live':continue
 print(file.stem,rows[-1]['event'],rows[-1].get('reason',''))
 for row in rows:
    if row['event']=='response':
        a=row['answer']
        print(row['role'],{k:v for k,v in a.items() if k in ['status','disposition','independentConcern','concern','openQuestions','finding','comparison','recommendation']})
