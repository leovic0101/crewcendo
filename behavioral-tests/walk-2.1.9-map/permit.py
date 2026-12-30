"""Separate, fixed, deny-by-default dispatch check. No model or workspace code."""
import sys,json,time,re

def authorize(g):
    if set(g)!={'task','index','role','run','token','input','expires','model','tools','build','receipts'}:return False
    i=g['index']
    if type(i)!=int or not 0<=i<5 or g['role']!=('Compass','Probe','Compass','Lens','Compass')[i]:return False
    if type(g['receipts'])!=int or g['receipts']!=i or g['tools']!=[] or g['task']!='M0-04':return False
    if not all(re.fullmatch('[0-9a-f]{64}',g[x]) for x in ('build','input','token','run')):return False
    if not re.fullmatch('copilot/[a-zA-Z0-9._:-]{1,100}',g['model']) or 'auto' in g['model'].lower():return False
    return type(g['expires'])==int and 0<g['expires']-time.time_ns()<=3000000000

if __name__=='__main__':
    g=json.loads(sys.stdin.buffer.read(2048))
    if not authorize(g):sys.exit(2)
    print(json.dumps(g))
