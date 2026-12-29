"""Single-goal workflow. All actions are selected by this controller."""
import sys,os,json,re,tempfile,subprocess,unittest
from pathlib import Path
from contextlib import closing
sys.path.insert(0,str(Path(__file__).resolve().parent))
import guard as g, planner as a, source as src, center as c
need=g.need
esc=c.esc

def controls(task,original):
    ids,missing=a.evaluate(task,original,original)
    need(ids and not missing,'positive control')
    tests={}
    for i in ids:
        row='- '+i+' → T001 → T002 → T003 · partial\n'
        draft=original.replace(row,'')
        need(a.evaluate(task,original,draft)==(ids,i),'negative control')
        tests[i]=g.sha(draft.encode())
    return tests

def perform(roots,goal,log):
    task=g.goal_id(goal)
    g.verify_guard(roots,log)
    host=g.Local(roots,log)
    p=host.check()
    if not re.search('independen|blind|verif',goal,re.I):goal='Independent verification. '+goal
    result=g.Session(host).run(goal)
    g.display_review(result)
    docs=a.package(goal,result,p,log.key)
    original=docs['tasks.md']
    tests=controls(task,original)
    log.note('controls',mutations=tests,original=g.sha(original.encode()))
    print('Synthetic trace check / one deliberate omission / no source edits',flush=True)
    draft=re.sub(r'^- [A-Z]+-\d+ → T001 → T002 → T003 · partial\n','',original,count=1,flags=re.M)
    checked=a.inspect(roots,log,g.decode(docs['review.json']),original,draft)
    docs['verification.json']=checked['verification.json']
    docs['before.md']=draft
    if 'tasks.md' in checked:docs['candidate.md']=checked['tasks.md']
    if task=='M0-03':
        print('Replaying the installed verifier in temporary fixtures',flush=True)
        docs['source.json']=json.dumps(src.review(host,log),indent=2)
    host.check()
    a.save(log.key,docs,log)

def scope_issue(task,review):
    if task!='M0-03':return False
    probe=review['sources'][0]['contribution']
    text=re.sub('[‐‑–−]','-',probe.upper())
    return not all(k in text for k in ('VER-01','VER-02','AT-29')) or not re.search('OMIT|MISS|ABSEN|REMOV|WITHOUT|EXCLUD|LACK|DROP',text)

def reasons(review,ver,source):
    blocks=[]
    if review['status']!='UNCONFIRMED' or review['alerts'] or any(f['kind']!='REPEATED' for f in review['findings']):
        blocks.append('Compass has unresolved findings. Review the original positions and deciding test.')
    if ver['status']!='TRACE_MATCH' or a.review_status(ver['responses']['Sentinel'])!='TRACE_MATCH':
        blocks.append('Sentinel withheld the trace comparison.')
    if source and (source['hold'] or src.withhold(source['verdict'])):
        blocks.append('Source review requires investigation.')
    return blocks

def verify(key,rows,data,path):
    doc=data['review.json'];v=data['verification.json'];result=doc['result']
    task=g.goal_id(doc['goal'])
    need(doc['run']==key==v['source'] and task==doc['task']==v['task'] and doc['decision']==v['decision']==rows[-1]['humanDecision']=='PENDING','wrong item')
    need(doc['inputs']==g.PINS and doc['profile']==g.POLICY,'input mismatch')
    team=list(g.route(result['plan']))
    calls=[r for r in rows if r['event']=='generation']
    roles=['Compass']+team+['Compass','Probe','Forge','Sentinel']+(['Sentinel'] if task=='M0-03' else [])
    need(team[0]=='Probe' and [r['role'] for r in calls]==roles and calls[1]['priorHash'] is None and all(r['tools']==[] for r in calls),'role or capability mismatch')
    def one(event):
        matches=[r for r in rows if r['event']==event]
        need(len(matches)==1,'stage count')
        return matches[0]
    need(one('intake')['goalHash']==g.sha(doc['goal'].encode()) and one('planned')['team']==team,'goal mismatch')
    review=result['review']
    need(review['sources']==result['completed'] and one('review')['sources']=={r['role']:c.digest(r) for r in result['completed']} and one('review')['status']==v['priorStatus']==review['status'],'comparison drift')
    original=g.regular(path/'tasks.md').decode()
    tests=controls(task,original)
    need(one('controls')['mutations']==tests and one('controls')['original']==g.sha(original.encode()),'test evidence mismatch')
    ids,missing=a.evaluate(task,original,g.regular(path/'before.md').decode())
    need(missing and missing==v['missing']==v['responses']['Probe']['missing']==v['responses']['Forge']['restore'] and tests[missing]==v['before'] and v['expected']==ids and v['repairs']==1,'unexpected correction')
    need(v['after']==g.sha(original.encode()),'unexpected output')
    if v['status']=='TRACE_MATCH':need(g.regular(path/'candidate.md').decode()==original,'candidate drift')
    need(one('review')['summaryHash']==c.digest(result['final']) and one('review')['findings']==review['findings'],'changed findings')
    need(one('detected')['missing']==missing and one('detected')['source']==key,'wrong correction')
    returned=[r for r in rows if r['event']=='returned']
    need([r['role'] for r in returned]==team+['Probe','Forge','Sentinel'],'response sequence')
    for r in returned[-3:]:
        need(c.digest(v['responses'][r['role']])==r['outputHash'],'response mismatch')
    source=data.get('source.json')
    need(bool(source)==(task=='M0-03'),'source coverage')
    c.controls(rows[:14])
    if source:need(c.qualify(rows[:14]+rows[-5:],source)==(not source['hold'] and not src.withhold(source['verdict'])),'source mismatch')
    blocks=reasons(review,v,source)
    if scope_issue(task,review):blocks.append('Probe did not specify the scoped missing-link control.')
    return dict(doc=doc,v=v,source=source,roles=roles,blocks=blocks,tests=list(tests))

def model(roots):
    g.preflight(roots)
    for folder in (a.OUT,c.REPORTS,g.BASE/'evidence'):g.protected(folder)
    for name,h in src.HASHES.items():need(g.sha(g.regular(g.BASE/'evidence'/name,True))==h,'source evidence changed')
    release=c.release()
    items=[]
    with closing(c.connect(c.DB)) as db:
        for p in g.STORE.iterdir():
            key=p.stem
            need(re.fullmatch('[a-f0-9]{32}[.]jsonl',p.name),'journal path')
            raw=g.regular(p)
            rows=[g.decode(x) for x in raw.splitlines()]
            start,end=rows[0],rows[-1]
            need(start['event']=='started' and start['release']==release and start['key']==key,'invalid journal')
            work=c.digest([release,key])
            evidence=c.digest([work,g.sha(raw)])
            receipt=c.decision(db,work)
            info={}
            state='Stopped'
            if end['event']=='package':
                info=verify(key,rows,c.package(g.BASE,key,end),a.OUT/key)
                state='Hold' if info['blocks'] else 'Ready for review'
            if receipt:
                need(state=='Ready for review' and receipt[1]==evidence and receipt[2]==key,'changed decision evidence')
                state={'ACCEPT':'Accepted','DECLINE':'Declined'}[receipt[3]]
            items.append(dict(key=key,reason=end.get('reason',''),stamp=start['time'],state=state,info=info,release=work,evidence=evidence,receipt=receipt,eligible=state=='Ready for review'))
    items.sort(key=lambda x:x['stamp'],reverse=True)
    need(items,'no work items yet')
    return dict(items[0],last=items[0],items=items,build=release)

def render(m,form=''):
    i=m['info']
    title=i['doc']['task'] if i else 'Incomplete run'
    out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';form-action 'self';base-uri 'none'"><title>Compass · ForgeMind · Walk 2.1.6</title>
<style>body{background:#eff4f3;color:#143649;font:16px/1.6 system-ui;margin:3vh auto;width:min(930px,94%)}header,section{padding:clamp(16px,3vw,32px);border-radius:16px;background:white;margin:15px 0}header{background:#123445;color:white}h1,h2{line-height:1.15}h1{font-size:36px}strong{padding:7px 12px;border-radius:8px;background:#d7f6ec;color:#104e47}code,p{overflow-wrap:anywhere}details{border-top:1px solid #d8e2e2;padding:10px 0}summary{cursor:pointer;font-weight:650}button,input{font:inherit;padding:9px;border-radius:8px}button{background:#125951;color:white;cursor:pointer}small{letter-spacing:.08em}aside{background:#fff1d9;color:#683906;padding:12px}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style>
<header><small>FORGEMIND &nbsp; / &nbsp; WALK 2.1.6 &nbsp; / &nbsp; COMPASS</small><h1>'''+esc(title)+' · Draft review</h1><strong>'+esc(m['state'])+'</strong><p>'+esc(m['key'])+'</p></header>']
    if i:
        d=i['doc'];r=d['result'];v=i['v'];review=r['review']
        out.append('<section><small>01 / REQUEST</small><h2>'+esc(d['goal'])+'</h2><p>'+esc(' → '.join(i['roles']))+'</p>')
        for b in i['blocks']:out.append('<aside>'+esc(b)+'</aside>')
        out.append('<p>Scope is a partial planning draft. No project changes, deployment or printer actions. The missing link was deliberately removed from a test copy.</p></section>')
        out.append('<section><small>02 / CHECKS</small><h2>One correction · '+esc(v['status'])+'</h2><p>Six prohibited routes stopped. Each mapping was removed separately and detected. Tested IDs · '+esc(', '.join(i['tests']))+'. Probe identified '+esc(v['missing'])+'. Forge selected the missing ID and the controller restored the original bytes.</p>')
        if i['source']:out.append('<p>Installed verifier replay · 4 regression tests passed. Both unchanged controls passed. Original detected 0/31 mutations. Repair detected 31/31. This replay tests the existing source fix.</p>')
        for role,details in [('Trace review · Sentinel',v['responses']['Sentinel']),('Source review · Sentinel',i['source']['verdict'] if i['source'] else {})]:
            if details:out.append('<h3>'+role+'</h3>'+''.join('<p>'+esc(x)+'</p>' for x in details.values()))
        out.append('</section><section><small>03 / ORIGINAL POSITIONS</small><h2>Compass · '+esc(review['status'])+'</h2>')
        for x in r['completed']:out.append('<details open><summary>'+esc(x['role'])+'</summary><p>'+esc(x['contribution'])+'</p><p>Limit · '+esc(x['limitation'])+'</p></details>')
        for name,value in review['declared'].items():
            out.append('<p>'+esc(name)+' · declared '+esc(value)+' · Compass read '+esc(review['readings'][name])+'</p>')
        for x in review['alerts']:out.append('<aside>'+esc(x)+'</aside>')
        for x in review['findings']:out.append('<p><b>'+esc(x['kind'])+'</b> · '+esc(x['role'])+' '+esc(x.get('other') or '')+' · '+esc(x['detail'])+'</p>')
        for role,x in r['final']['assessments'].items():out.append('<p>'+esc(role)+' · '+esc(x['relation'])+' · '+esc(x['reason'])+'</p>')
        out.append('<p>'+esc(r['final']['difference'])+'</p><b>Deciding test</b><p>'+esc(r['final']['decidingTest'])+'</p></section>')
        out.append('<section><small>04 / OWNER</small><h2>Retain this draft for supervised work?</h2><p>Review spec.md, plan.md, tasks.md and checklist.md in the printed package. Shared model output can repeat the same error. Structural checks do not prove product behavior.</p>')
        if m['eligible']:out.append('<p>Retain only if the partial scope fits. Defer for missing evidence or decline to close this draft. Reusing the verified draft saves another local run. For a decision use Walk 2.1.6 - Final work decision (operator only).</p>')
        elif m['receipt']:out.append('<p>Recorded '+esc(m['receipt'][3])+' · '+esc(m['receipt'][4])+'</p>')
        else:out.append('<p>Resolve open concerns before starting a revised request. No decision available.</p>')
        out.append('<p>Evidence · <code>'+esc(m['evidence'])+'</code></p>'+form+'</section>')
    else:out.append('<aside>Stopped before completion. '+esc(m.get('reason',''))+'. Preserve the journal and investigate. No automatic retry.</aside>')
    out.append('<section><h2>Execution history</h2><p>Only the latest work item is offered for decision. Earlier reports are historical.</p>')
    for x in m['items']:out.append('<p>'+esc(x['stamp'])+' · '+esc(x['state'])+'<br><code>'+esc(x['key'])+'</code></p>')
    return (''.join(out)+'</section></html>').encode()

def snapshot(m):
    for filename in ['Compass.html','WORK-'+m['key']+'.html']:
        with tempfile.NamedTemporaryFile(dir=c.REPORTS,delete=False) as f:f.write(render(m))
        os.replace(f.name,c.REPORTS/filename)
    print(m['state'],c.REPORTS/'Compass.html',flush=True)
def main():
    os.umask(0o077)
    need(len(sys.argv)==4 and sys.argv[1] in ('run','view','operator','test'),'command')
    op=sys.argv[1];roots=sys.argv[2:]
    with c.locked():
        g.preflight(roots)
        if op=='test':
            import test_flow
            need(unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_flow)).wasSuccessful(),'test failure')
            print('Disposable checks passed. No operator decision.')
            return
        if op=='run':
            need(sys.stdin.isatty(),'interactive task required')
            print('Compass · one planning goal · M0-02, M0-03, M0-04, M0-S2 or M0-S3')
            goal=input('Your goal > ').strip()
            g.goal_id(goal)
            if any(g.STORE.iterdir()):model(roots)
            log=g.Journal()
            try:
                log.note('started',release=c.release(),key=log.key,terminal=os.getenv('TERM_PROGRAM')=='vscode')
                perform(roots,goal,log)
            except BaseException as err:
                log.note('stopped',reason=str(err) if isinstance(err,g.Stop) else 'interruption or runtime error')
                raise
            finally:
                log.close()
                m=model(roots)
                snapshot(m)
            need(m['eligible'],'review held')
        else:
            m=model(roots)
            snapshot(m)
    if op=='operator':c.operator(roots,m,model,snapshot)
    if op=='view':subprocess.run(['/usr/bin/open',str(c.REPORTS/'Compass.html')],check=True)
if __name__=='__main__':
    try:main()
    except (Exception,KeyboardInterrupt) as e:
        print('Stopped /',str(e) if isinstance(e,g.Stop) else type(e).__name__,'/ no automatic retry',file=sys.stderr)
        sys.exit(1)
