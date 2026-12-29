"""Offline Walk 2.1.2 recheck. No model execution, permissions or acceptance writes."""
from pathlib import Path
import argparse, json, subprocess, sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import walk as w
from campaign import campaign

def run():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--exports',nargs=3,type=Path,metavar=('M003','M002','M001'))
    args=cli.parse_args()
    release=w.verify(w.ROOM,w.render())
    w.safe(w.FM,w.WS.name,w.NEW)
    w.safe(w.FM,'tests/test_m0_scope.py','5af96f6733b74cb3b34cf3c57ab559e4ce2b5ec04659a56ac3fa24842c0e587e')
    w.safe(w.FM,w.SPECS.removeprefix('forgemind/')+'contracts/m0-scope.json','cce2499a3a130f17504f952feaa089e0d7a8664ca25414b728b47b47e46c44bc')
    print('Reviewed profiles, inputs, workspace and development artifacts match',release,flush=True)
    for name in ['test_install.py','test_trace.py']:
        subprocess.run([sys.executable,'-I','-B',str(HERE/name)],check=True)
    if args.exports:
        observation=campaign(*args.exports)
        print(json.dumps(observation,indent=2))
    else:
        print('Offline controls only. Add --exports with three private paths to audit observed sessions.')
    print('Operator review pending. No acceptance or release action.')
if __name__=='__main__':
    try:run()
    except (OSError,TypeError,AttributeError,KeyError,ValueError,IndexError,subprocess.CalledProcessError) as e:
        sys.exit('BLOCKED: '+(str(e) if type(e)==ValueError else 'Review failed check, files or export format'))
