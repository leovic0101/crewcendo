import sys,os,signal,time,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import flow as f
g,c,b=f.g,f.c,f.broker
def parse(raw):
    x=g.decode(raw)
    g.exact(x,['goal','model'])
    g.need(x['goal']=='M0-02','unsupported task')
    return f.provider(x['model'])
def cancel(*args):raise InterruptedError()
def chat(roots,mode):
    g.MODEL=parse(sys.stdin.buffer.readline(1024))
    if any(g.STORE.iterdir()):
        old=f.model(roots)
        if old['eligible'] or old['state']=='Hold':
            b.status(dict(state=old['state'],route='No calls',key=old['key'],summary='Existing design preserved.',detail=old['detail']))
            return
    job=g.Journal()
    ctl=b.Controller(job,mode)
    try:
        job.note('started',key=job.key,mode=mode,model=g.MODEL,release=c.release(),channel='vscode-copilot')
        answers=[]
        for i,(role,stage) in enumerate(f.ROUTE):
            p=g.preflight(roots)
            body=f.request(p,i,answers,g.MODEL)
            req=dict(role=role,stage=stage,tools=[],bodyHash=c.digest(body))
            ctl.prepare(req)
            job.note('generation',role=role,issued=time.time_ns(),authorization=req['authorization'])
            b.status(dict(progress=role+' · '+stage))
            reply=ctl.request(body)
            g.preflight(roots)
            value=g.decode(reply['message']['content'])
            f.validate(value,f.schemas[i])
            job.note('response',role=role,answer=value)
            answers.append(value)
            if i==0:ctl.plan(f.TEAM)
        g.need(mode=='live','drill')
        folder=g.BASE/'packages'/job.key
        folder.mkdir(mode=0o700)
        docs=f.evidence(answers)
        for name,text in docs.items():
            with (folder/name).open('xb') as fp:fp.write(text.encode())
            (folder/name).chmod(0o400)
        job.note('package',digest=c.digest(docs))
    except BaseException as err:
        why=str(err) if isinstance(err,g.Stop) else type(err).__name__
        job.note('stopped',reason=why)
        b.status(dict(state='Stopped',error=why if isinstance(err,g.Stop) else 'Stopped at request '+str(ctl.seq),calls=ctl.seq,key=job.key))
        return
    finally:job.close()
    m=f.model(roots)
    f.snapshot(m)
    b.status(dict(state=m['state'],route=' → '.join(k for k,_ in f.ROUTE),key=job.key,summary='M0-02 · 14 risk scenarios and proposed interface contracts. SEC-01 and AT-23 remain partial.',detail=m['detail']))
def main():
    os.umask(0o077)
    op=sys.argv[1];roots=sys.argv[2:4]
    g.need(len(sys.argv)==4 or (op=='view' and len(sys.argv)==5),'command')
    with c.locked():
        g.preflight(roots)
        if op in ('disabled','lost','timeout','live'):
            signal.signal(signal.SIGTERM,cancel)
            return chat(roots,op)
        g.need(op in ('view','operator'),'action')
        m=f.model(roots)
        g.need(len(sys.argv)==4 or sys.argv[4]==m['key'],'stale item')
        f.snapshot(m)
    if op=='operator':c.operator(roots,m,f.model,f.snapshot)
    else:subprocess.run(['/usr/bin/open',str(c.REPORTS/('WORK-'+m['key']+'.html'))],check=True)
if __name__=='__main__':main()
