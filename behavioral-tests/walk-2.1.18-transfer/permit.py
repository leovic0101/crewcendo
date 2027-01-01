"""Independent route and short-lived request authorization."""
import re,sys,json,time
ROLES=('Probe','Lens','Scribe','Bastion','Forge','Sentinel','Scout','Anchor','Atlas')
def parse(line):
    m=re.fullmatch(r'([A-Z][A-Z0-9_-]{0,39})(?: ([^\x00-\x1f\x7f-\x9f\u2028-\u202e\u2066-\u2069]{1,600}))?',line)
    if not m or line!=line.strip():raise ValueError('use a task ID and optional single line objective')
    return m[1],m[2] or ''
ROUTE=['Compass','Forge','Compass','Anchor','Compass','Probe','Compass','Probe','Compass','Atlas','Compass','Bastion','Compass','Sentinel','Compass','Lens','Compass','Scribe','Compass']
def valid(route):
    return 0<len(route)<=len(ROUTE) and route==ROUTE[:len(route)]
def authorize(g):
    if set(g)!={'task','index','role','run','token','input','expires','model','tools','build','receipts','route'}:return False
    i=g['index'];r=g['route']
    return (isinstance(r,list) and valid(r) and type(i)==int and i==len(r)-1 and g['role']==r[-1] and
        type(g['receipts'])==int and g['receipts']==i and g['tools']==[] and g['task']=='T001' and
        all(re.fullmatch('[0-9a-f]{64}',g[x]) for x in ('build','input','token','run')) and
        re.fullmatch('copilot/[a-zA-Z0-9._:-]{1,100}',g['model']) and 'auto' not in g['model'].lower() and
        type(g['expires'])==int and 0<g['expires']-time.time_ns()<=3000000000)
if __name__=='__main__':
    g=json.loads(sys.stdin.buffer.read(4096))
    if not authorize(g):sys.exit(2)
    print(json.dumps(g))
