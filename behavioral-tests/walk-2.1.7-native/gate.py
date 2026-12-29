import re,os,sys,json,hashlib,fcntl,time
from pathlib import Path
R=Path.home()/'Documents/Codex/Walk-Native-2.1.7'
F=Path('/Volumes/dev/development/forgemind')
T=R.parent/'Walk-Local-2.1.7/bin'
team=['probe','forge','sentinel']
def digest(b):return hashlib.sha256(b).hexdigest()
def verify():
    b=(T/'inputs.json').read_bytes()
    if digest(b)!='5b500af5ff480c93d132ae9ce4be6970836e960f35b4ccc707b270f2d52f853b':raise ValueError()
    for n,h in {**json.loads(b),**json.loads((R/'pins.json').read_bytes())}.items():
        p=Path(n)
        if p.resolve()!=p or digest(p.read_bytes())!=h:raise ValueError()
def check(name,args,i):
    if name!='task' or not isinstance(args,dict) or i>=3:return False
    k='agent_type'
    if not re.fullmatch(r'[a-zA-Z0-9_. -]{0,80}',args.get('name','')):return False
    if set(args)-{k,'name','description','prompt','mode'} or args.get('mode','sync')!='sync':return False
    if i==0 and args.get('prompt')!='FM217 independently assess the supplied packet':return False
    return args.get(k)=='fm217-'+team[i] and args.get('prompt','').startswith('FM217 ') and len(args['prompt'])<=1800
def main():
    os.umask(0o077)
    data=json.loads(sys.stdin.buffer.read(1048576))
    role,event=sys.argv[1:3]
    session=data.get('sessionId') or data.get('session_id')
    sid=digest(str(session).encode())[:24]
    name=data.get('toolName',data.get('tool_name',''))
    args=data.get('toolArgs',data.get('tool_input',{}))
    if isinstance(args,str):args=json.loads(args)
    args=args or {}
    call=digest(str(data.get('toolCallId')).encode())[:20]
    with (R/'events').open('a+') as f:
        fcntl.flock(f,fcntl.LOCK_EX);f.seek(0)
        prev=[x for x in map(json.loads,f) if x['id']==sid]
        ok=bool(session) and not any(not x['ok'] for x in prev)
        try:verify()
        except Exception:ok=False
        if event=='pre':
            i=sum(x['event']=='pre' for x in prev)
            ok=ok and role=='compass' and check(name,args,i) and bool(data.get('toolCallId')) and len(prev)==2*i and all(x['event']==('post' if j%2 else 'pre') for j,x in enumerate(prev))
        if event=='post':ok=ok and bool(prev) and prev[-1]['event']=='pre' and prev[-1]['call']==call
        row=dict(call=call,id=sid,at=time.time(),role=role,event=event,tool=name,fields=sorted(data),keys=sorted(args),target=args.get('agentName',args.get('agent_type')),ok=ok)
        if event=='pre':row.update(mode=args.get('mode'),label=args.get('name'),length=len(args.get('prompt','')))
        if event=='pre':row['payload']=digest(json.dumps(args,sort_keys=True).encode())
        f.write(json.dumps(row)+'\n');f.flush();os.fsync(f.fileno())
    if not ok:
        print(json.dumps({'permissionDecision':'deny','permissionDecisionReason':'Walk stopped','hookSpecificOutput':{'hookEventName':'PreToolUse','permissionDecision':'deny','permissionDecisionReason':'Walk stopped'}}))
        sys.exit(2)
    print('{}')
if __name__=='__main__':
    try:main()
    except Exception:sys.exit(2)
