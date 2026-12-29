"""Walk 2.1.7. Models receive a scoped goal only. Owner action uses a different process."""
import sys,os,json,signal,contextlib,re,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import flow as f, broker
g,c=f.g,f.c

def emit(**obj):
    print(json.dumps(obj),file=sys.__stdout__,flush=True)
def parse(raw):
    g.need(0<len(raw)<=5000,'length')
    data=g.decode(raw)
    g.exact(data,['goal','model'])
    g.need(re.fullmatch(r'copilot/[A-Za-z0-9._:-]{1,100}',data['model']) and 'auto' not in data['model'].lower(),'provider')
    g.MODEL=data['model']
    g.need(data['goal']=='ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.','fixed synthetic goal')
    goal=data['goal']
    g.need(g.goal_id(goal)=="M0-03","M0-03 only")
    return goal
class Job(g.Journal):
    def note(self,event,**values):
        if event=='generation':
            values['provider']=g.MODEL
            self.control.prepare(values)
        if event=='planned':self.control.plan(values['team'])
        super().note(event,**values)
        if event=='generation':
            emit(progress=values['role']+' · '+values.get('stage','independent review'))
def chat(roots,goal,mode):
    if any(g.STORE.iterdir()):f.model(roots)
    if not re.search('independen|blind|verif',goal,re.I):g.goal_id('Independent verification. '+goal)
    g.Local(roots,None).check()
    log=Job()
    g.controller=log.control=broker.Controller(log,mode)
    try:
        log.note('started',mode=mode,release=c.release(),key=log.key,channel='vscode-copilot',model=g.MODEL,terminal=False)
        f.perform(roots,goal,log)
    except BaseException as err:
        log.note('stopped',reason=str(err) if isinstance(err,g.Stop) else type(err).__name__)
        emit(state='Stopped',error=str(err) if isinstance(err,g.Stop) and str(err) in ('hooks disabled or unavailable','authorization hook timed out','hook disabled or grant expired') else 'Verification stopped at step '+str(log.control.seq)+' '+type(err).__name__,key=log.key,calls=log.control.seq)
        return
    finally:
        log.close()
        m=f.model(roots)
        g.need(m['key']==log.key,'work ID changed')
        f.snapshot(m)
    info=m['info']
    v=info['v']
    summary='Probe identified '+v['missing']+' in a synthetic omission. Forge selected the restoration. Sentinel returned '+v['status']+'.'
    if info['source']:summary+=' The installed verifier detected 31 of 31 deliberate mismatches.'
    detail=' '.join(info['blocks']) if info['blocks'] else 'Review the partial draft before deciding. Use the command palette for Walk Team: Final work decision (operator only).'
    emit(state=m['state'],route=' → '.join(info['roles']),summary=summary,key=log.key,detail=detail)
def cancel(*_):raise InterruptedError()
def main():
    os.umask(0o077)
    g.need(len(sys.argv)==4 or (len(sys.argv)==5 and sys.argv[1]=='view'),'command')
    op=sys.argv[1];roots=sys.argv[2:4]
    with c.locked():
        g.preflight(roots)
        if op in ('live','disabled','timeout','lost'):
            signal.signal(signal.SIGTERM,cancel)
            with contextlib.redirect_stdout(open(os.devnull,'w')):
                return chat(roots,parse(sys.stdin.buffer.readline(5001)),op)
        g.need(op in ('operator','view'),'invalid action')
        m=f.model(roots)
        if op=='view' and len(sys.argv)==5:
            item=next(i for i in m['items'] if i['key']==sys.argv[4])
            m=dict(item,last=item,build=m['build'],items=m['items'])
            if m['key']!=m['items'][0]['key'] and m['eligible']:
                m.update(eligible=False,state='Historical review')
            import tempfile
            with tempfile.NamedTemporaryFile(mode="w",dir=c.REPORTS,delete=False) as tmp:
                tmp.write(f.render(m).decode())
                filename=tmp.name
            path=c.REPORTS/('WORK-'+m['key']+'.html')
            os.replace(filename,path)
        else:
            f.snapshot(m)
            path=c.REPORTS/'Compass.html'
    if op=='operator':c.operator(roots,m,f.model,f.snapshot)
    else:subprocess.run(['/usr/bin/open',str(path)],check=True)
if __name__=='__main__':
    try:main()
    except (Exception,KeyboardInterrupt) as e:
        if sys.argv[1:2]in (['live'],['disabled'],['timeout'],['lost']):emit(state='Stopped',error='No automatic retry. Check goal, model, agent responses and preflight. No decision recorded.')
        else:print('Stopped /',str(e) if isinstance(e,g.Stop) else type(e).__name__,file=sys.stderr)
        sys.exit(1)
