"""Recheck three private Local sessions. Do not submit chats or grant approvals."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import verify, check

def campaign(coverage, interface, owner):
    rows = [verify(coverage, 'M0-03'), verify(interface, 'M0-02'), verify(owner, 'M0-01', True)]
    check(len({row['exportDigest'] for row in rows})==3, 'Use separate exports')
    check(len({row['profileSet'] for row in rows})==1, 'Profile set changed between runs')
    check(len({row['resolvedModel'] for row in rows})==1, 'Use the same model for comparison')
    check(set(rows[0]['route'])!=set(rows[1]['route']), 'Different teams were not demonstrated')
    return {'observations':rows,'humanReview':'PENDING','acceptanceRecorded':False}

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('coverage','interface','owner'):cli.add_argument(key,type=Path)
    args=cli.parse_args()
    try:print(json.dumps(campaign(args.coverage,args.interface,args.owner),indent=2))
    except (OSError,TypeError,AttributeError,KeyError,ValueError,IndexError) as e:
        sys.exit('REVIEW REQUIRED: '+(str(e) if type(e)==ValueError else 'Malformed export or incompatible installation'))
