"""Compass closeout. Refresh views, verify evidence, fail closed. Never issue approval."""
import argparse,sys,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parent/'templates/project-docs'))
import product,render,gate,documents
def check(root,key,ready=False):
    root=root.resolve(strict=True)
    if (root/'docs').is_symlink():raise ValueError('Linked docs refused')
    render.save(root,render.generate(root),False)
    product.refresh(root)
    documents.run(root,False)
    plan=product.model(root)
    f=next((f for f in plan['features'] if f['id']==key),None)
    if not f or f['state']!='Track':raise ValueError('Expected a tracked feature')
    print(key,'·',f['gate'])
    print('Evidence basis',gate.basis(root,f))
    if plan['unmapped']:raise ValueError('Map all backlog tasks before closure')
    if f['gate']!='Verified' and not (ready and f['gate']=='Ready for owner'):
        raise ValueError('Incomplete. Preserve owner decisions and reconcile outstanding checks.')
    if not ready and any(x['status']!='Accepted' for x in plan['features'] if x['id'] in f['depends']):
        raise ValueError('Prerequisite acceptance missing')
    product.refresh(root,check=True)
    render.save(root,render.generate(root),True)
    print('Ready for human review only' if ready else 'Closure evidence verified. No deployment or release authority.')
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('root',type=Path)
    cli.add_argument('feature')
    cli.add_argument('--ready',action='store_true')
    a=cli.parse_args()
    try:check(a.root,a.feature,a.ready)
    except (ValueError,KeyError,OSError,TypeError) as exc:cli.error(str(exc))
