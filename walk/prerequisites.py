import argparse,json,os,re
from pathlib import Path
def inspect(root,name):
    if not re.fullmatch('[0-9]{3}-[a-z0-9]+(-[a-z0-9]+)*',name):raise ValueError('Unsafe feature selector')
    f=root/'specs'/name
    if list((root/'specs').glob(name[:4]+'*'))!=[f]:raise ValueError('Missing or ambiguous feature prefix')
    for p in [f/x for x in ['spec.md','plan.md','tasks.md']]+[root/'.specify/memory/constitution.md']:
        if p.resolve()!=p or not p.is_file() or not p.stat().st_size:raise ValueError('Missing or unsafe '+p.name)
    return dict(FEATURE_DIR=str(f),AVAILABLE_DOCS=[s for s in ('research.md','data-model.md','contracts/','quickstart.md','tasks.md') if (f/s).exists()])
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for opt in ['--json','--require-tasks','--include-tasks']:ap.add_argument(opt,action='store_true')
    ap.parse_args()
    print(json.dumps(inspect(Path(__file__).resolve().parents[1],os.getenv('SPECIFY_FEATURE','001-queue-summary'))))
