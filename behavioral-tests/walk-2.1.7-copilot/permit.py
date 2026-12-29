"""Independent preToolUse policy. Only bound, synchronous, single-role requests."""
import sys,json,time,re
def valid(x):
    if set(x)!={'run','ordinal','nonce','role','stage','input','build','expires','team','tools','task'}:return False
    if not all(isinstance(x[k],str) and re.fullmatch('[a-f0-9]{'+str(n)+'}',x[k]) for k,n in [('run',32),('nonce',64),('build',64),('input',64)]):return False
    now=time.time_ns()
    if type(x['expires'])!=int or not now<x['expires']<=now+3000000000 or x['tools']!=[] or x['task']!='M0-03':return False
    i=x['ordinal'];t=x['team']
    if type(i)!=int or i<0 or type(t)!=list:return False
    if i==0:return t==[] and x['role']=='Compass' and x['stage']=='plan'
    if len(t) not in (2,3) or t[0]!='Probe' or len(set(t))!=len(t) or not set(t)<=set('Anchor Atlas Bastion Forge Lens Probe Scout Scribe Sentinel'.split()):return False
    route=[('Compass','plan')]+[(r,'work') for r in t]+[('Compass','final'),('Probe','trace'),('Forge','trace'),('Sentinel','trace'),('Sentinel','source')]
    return i<len(route) and route[i]==(x['role'],x['stage'])
def main():
    e=json.loads(sys.stdin.buffer.read(8192))
    if set(e)!={'toolName','toolArgs'} or e['toolName']!='task' or not valid(e['toolArgs']):sys.exit(2)
    if sys.argv[1:]==['stall']:time.sleep(8)
    print(json.dumps({'permissionDecision':'allow','grant':e['toolArgs']}))
if __name__=='__main__':main()
