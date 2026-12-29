import os,sys,secrets,subprocess,time,select,re
import guard as g
import permit
def verify_profile():
    for base in [g.FM/'.github/agents',g.SC/'agents',g.SC/'.github/agents',g.Path.home()/'.copilot/agents']:
        if base.exists():
            for p in base.rglob('*.agent.md'):
                g.need('fm217-' not in p.name.lower() and not re.search(rb'(?im)^name:\s*["\x27]?fm217-',g.regular(p)),'retired profile detected')
def built():return g.sha(g.regular(g.BIN/'files.json',True))
def status(x):
    print(g.encode(x).decode(),file=sys.__stdout__,flush=True)
def available(nonce):
    status({'check':nonce})
    if not select.select([sys.stdin],[],[],2)[0]:return False
    reply=g.decode(sys.stdin.buffer.readline(512))
    return reply==dict(enabled=True,nonce=nonce) and reply['enabled'] is True
def invoke(req,stall):
    cmd=['/usr/bin/python3','-I','-B',str(g.BIN/'permit.py')]+(['stall'] if stall else [])
    try:
        res=subprocess.run(cmd,input=g.encode(dict(toolName='task',toolArgs=req)),capture_output=True,timeout=1,env={'PATH':'/usr/bin:/bin','HOME':str(g.Path.home())})
    except subprocess.TimeoutExpired:g.deny('authorization hook timed out')
    g.need(res.returncode==0 and not res.stderr and len(res.stdout)<8192,'authorization hook failed')
    return g.decode(res.stdout)
def accept(req,reply):
    g.need(g.encode(reply)==g.encode(dict(permissionDecision='allow',grant=req)) and permit.valid(req),'invalid or stale authorization')
class Controller:
    def __init__(self,job,mode):
        g.need(mode in ['live','disabled','timeout','lost'],'mode')
        self.mode=mode;self.job=job;self.seq=0;self.team=[];self.closed=False;self.pending=None
    def plan(self,roles):
        g.need(self.seq==1 and not self.team,'duplicate plan')
        self.team=list(roles)
    def prepare(self,v):
        g.need(not self.closed and self.pending is None,'closed controller')
        self.closed=True
        verify_profile()
        role=v['role'];stage=v.get('stage','source' if 'body' in v else 'trace')
        h=v['bodyHash'] if 'bodyHash' in v else g.sha(g.encode(v['body']))
        self.deadline=time.monotonic_ns()+3000000000
        req=dict(run=self.job.key,ordinal=self.seq,nonce=secrets.token_hex(32),role=role,stage=stage,input=h,build=built(),expires=time.time_ns()+3000000000,team=self.team[:],tools=v['tools'],task='M0-03')
        g.need(permit.valid(req),'forbidden route')
        g.need(available(req['nonce']) and self.mode!='disabled' and not(self.mode=='lost' and self.seq==1),'hooks disabled or unavailable')
        reply=invoke(req,self.mode=='timeout')
        accept(req,reply)
        self.pending=req
        v['authorization']=req
    def consume(self,body):
        x,self.pending=self.pending,None
        g.need(self.closed and x is not None,'no active authorization')
        g.need('tools' not in body and x['input']==g.sha(g.encode(body)) and x['ordinal']==self.seq and x['build']==built(),'authorization mismatch')
        g.need(available(secrets.token_hex(32)) and permit.valid(x) and time.monotonic_ns()<self.deadline,'hook disabled or grant expired')
        self.seq+=1
    def request(self,body):
        grant=self.pending
        self.consume(body)
        wire=g.encode(body).decode()
        g.need(len(wire)<50000 and not re.search(r'/Users/|/Volumes/|https?://|-----BEGIN |gh[pousr]_[A-Za-z0-9]{12}',wire),'unexpected cloud input')
        status(dict(infer=wire,grant=grant))
        g.need(select.select([sys.stdin],[],[],125)[0],'provider timeout')
        line=sys.stdin.buffer.readline(65537)
        g.need(len(line)<=65536 and line.endswith(b'\n'),'provider size')
        reply=g.decode(line)
        g.exact(reply,['nonce','model','text'])
        g.need(reply['nonce']==grant['nonce'] and reply['model']==g.MODEL and type(reply['text'])==str,'provider mismatch')
        raw=reply['text'].strip()
        if raw.startswith('```json\n') and raw.endswith('\n```'):raw=raw[8:-4]
        data=g.decode(raw)
        def validate(x,s):
            if s['type']=='object':
                g.exact(x,s['required'])
                for k,v in x.items():validate(v,s['properties'][k])
            elif s['type']=='array':
                g.need(type(x)==list,'expected array')
                for v in x:validate(v,s['items'])
            else:
                g.need(s['type']=='string' and type(x)==str and x in s.get('enum',[x]) and s.get('minLength',0)<=len(x)<=s.get('maxLength',2000),'invalid output')
        validate(data,body['format'])
        self.sent()
        return dict(done=True,done_reason='stop',model=g.MODEL,message=dict(role='assistant',content=raw))
    def sent(self):self.closed=False
def audit(rows,key,team):
    calls=[x for x in rows if x['event']=='generation']
    g.need(len(calls)==len(team)+6 and rows[0].get('mode')=='live','ineligible run')
    seen=set()
    model=rows[0].get('model','')
    g.need(rows[0].get('channel')=='vscode-copilot' and model.startswith('copilot/') and all(r.get('provider')==model for r in calls),'provider identity')
    for i,r in enumerate(calls):
        x=r['authorization']
        h=r['bodyHash'] if 'bodyHash' in r else g.sha(g.encode(r['body']))
        t=x['team']
        expected=['Compass']+team+['Compass','Probe','Forge','Sentinel','Sentinel']
        g.need(x['run']==key and x['ordinal']==i and x['role']==r['role']==expected[i] and x['input']==h and x['nonce'] not in seen and x['build']==built() and t==(team if i else []) and x['tools']==[] and x['task']=='M0-03','invalid dispatch evidence')
        seen.add(x['nonce'])
