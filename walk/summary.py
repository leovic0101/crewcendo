"""Read a consistent aggregate without changing message status."""
from pathlib import Path
import sys,json,sqlite3
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ledger as L

def summary(folder):
    counts={role:0 for role in sorted({b for a,b in L.ROUTES})}
    with L.transaction(folder) as db:
        for item,state in L.verify(db)[1].values():
            if state=='QUEUED':
                counts[item['recipient']]+=1
    return {'pending':sum(counts.values()),'recipients':counts}

if __name__=='__main__':
    try:print(json.dumps(summary(Path(__file__).resolve().parents[1]/'.walk'),indent=2))
    except (ValueError,KeyError,OSError,sqlite3.Error,TypeError):
        sys.exit('Unavailable. Verify the initialized Walk ledger before retrying.')
