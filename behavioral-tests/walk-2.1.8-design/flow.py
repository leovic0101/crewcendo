"""One scoped M0-02 design. All model replies are inert data."""
import re,os,sys,time,sqlite3,tempfile,html,json
from pathlib import Path
from contextlib import closing
import guard as g, center as c, broker, permit
need=g.need
TEAM=['Probe','Bastion','Atlas','Sentinel']
ROUTE=[('Compass','plan'),('Probe','test'),('Bastion','risk'),('Atlas','design'),('Sentinel','review'),('Compass','final')]
RISKS={
 'injection':'Instructions in STL header or filename',
 'fabrication':'Model invents a measurement or report key',
 'csrf':'Cross-site request forgery',
 'host':'DNS rebinding and invalid Host',
 'session':'Stolen or fixed login session',
 'script':'Script in displayed STL name',
 'mesh':'Oversized or malformed STL',
 'endpoint':'Non-loopback or cloud model endpoint',
 'export':'Traversal, symlink or overwrite during export',
 'revision':'Stale decision after units change',
 'promotion':'Demo mistaken for acceptance',
 'dependency':'Compromised dependency',
 'lan':'Unauthorized LAN client',
 'controller':'Substituted controller or attempt to send a command'}
ERRORS='INVALID_INPUT NOT_AUTHORIZED STALE UNSUPPORTED LIMIT OFFLINE BLOCKED UNKNOWN_OUTCOME'.split()
LIMITS="""M0 design only. No promotion, production, device, print authority, slicer, transport or real credentials. SUP-01 isolation must be verified by owner before implementation. Scripted fakes for tests. Both terminal and loopback web share Core. Local model is unqualified and optional. No raw files or names to model. Proposal contains only candidate IDs and cited report keys. Measurements from Ledger. Owner narrowed this review to inspection only. ADR 0002 export objective deferred, never enabled. All export and handoff requests denied. No M0 exit claim. Any change invalidates dependent evidence. UNKNOWN units block. Guardian always refuses device calls. AT-23 partial only."""
def baseline():
    return g.regular(g.BIN/'design.md',True).decode()
def context():
    base=g.FM/'specs/001-local-print'
    pins=g.decode(g.regular(g.BIN/'inputs.json',True))
    def read(name):
        path=base/name;b=g.regular(path)
        need(g.sha(b)==pins[str(path)],'project changed')
        return b.decode()
    task=read('tasks.md').split('- [ ] **M0-02**',1)[1].split('- [ ] **M0-03**',1)[0]
    refs=[line for line in read('spec.md').splitlines() if re.match(r'^- \*\*(SEC-01|GEO-02|NET-03|MCP-02|MCP-04|HITL-05|ACT-07|DAT-01|DAT-02|PLT-05)\*\*|^\| AT-23 ',line)]
    need(len(refs)==11 and g.decode(read('contracts/m0-scope.json'))['tasks']['M0-02']=={'SEC-01':'partial','AT-23':'partial'},'scope')
    return dict(task='M0-02'+task,source=refs,proposedContract=baseline(),adr0002=LIMITS,risks=RISKS)
def text(n=280):return dict(type='string',minLength=5,maxLength=max(480,n+250))
def choice(*opts):return dict(type='string',enum=list(opts))
status=choice('CLEAR','HOLD')
obj=g.obj
schemas=[
 obj(**{name:text() for name in TEAM},reason=text()),
 obj(tests=obj(**{k:text(320) for k in RISKS}),independentConcern=text(),status=status),
 obj(controls=obj(**{k:obj(boundary=text(160),control=text(300),residual=text(190),owner=dict(type='string',minLength=2,maxLength=100)) for k in RISKS}),status=status,concern=text()),
 obj(job=text(600),machine=text(400),operations=text(850),proposal=text(500),validation=text(500),errors=obj(**{k:text(200) for k in ERRORS}),trustFlows=text(650),tradeoff=text(360),openQuestions=text(420),status=status),
 obj(disposition=choice('REVIEW','HOLD'),finding=text(600),security=text(1600),architecture=text(1600),coverage=text(1600)),
 obj(summary=text(650),comparison=text(500),alternative=text(450),recommendation=text(480),firstTest=text(380),prerequisites=text(400),disposition=choice('REVIEW','HOLD'))]
instructions=[
 'Assign Probe and Bastion independent work, then Atlas design and Sentinel review. Give each a concrete outcome-neutral brief. Do not send a suspected defect, solution or expected verdict to Probe or Bastion. Keep your concerns in reason. Explain dependencies. The controller alone routes. Review the supplied proposed contract. Identify any critical issue in it before implementation. The register assigns risk ownership by job function. Human staffing is outside design authority. No additional routing.',
 'Derive an independent falsifiable proposed test for each named risk with synthetic input, action and observable expected outcome. Separate forged and colluding worker measurements from model schema, invented keys and UNKNOWN units. Use one fault at a time. Include zero device calls. State an independent concern.',
 'Independently design a defense for each risk. Boundary identifies actor, asset and flow. Residual describes remaining risk and physical consequence if later connected. Use the exact accountable lead in the register for each owner field. Include all safeguards from the task.',
 'Design the actual interface contract using the independent proposals and the provided ADR proposals. Use the exact method signatures from D including export(candidateId) and checkHandoff(exportId) as denial-only operations and respect K. Keep every interface consistent with the proposed contract or flag a conflict. No caller paths. Include fields, types, explicit UNKNOWN in both job and machine, shared operations with inputs and outcomes, strict model schema, error cases and open design questions. Include DETACHED fake-only controller. Distinguish future consequences. Give a practical cost tradeoff. Do not assign approval.',
 'Independently inspect the supplied drafts against the M0-02 task. Each proposal will be preserved in full. Report actual blockers in finding, otherwise explain the evidence. Give three distinct concrete improvements in security, architecture and coverage. Map the shared review checklist to the schema. Exactly ONE scenario and matching improvement per field security, architecture, coverage. Use compact labeled clauses in a single line per field under 100 words. Never combine all three in coverage. Use HOLD for a material defect, unresolved critical decision or insufficient evidence. REVIEW only means ready for a human to inspect.',
 'Reconcile original views without voting. Identify genuine conflict vs uncertainty or repeated findings. Preserve valid tests and distinguish future work from demonstrated behavior. Give one practical alternative, recommendation with cost and mitigations and the first M0-05 test plus prerequisites. Use HOLD for unresolved critical issues or any earlier hold. REVIEW only means ready for a human to inspect.']
def request(p,i,answers,model):
    role,stage=ROUTE[i]
    prior={} if i<3 else {ROUTE[j][0]:answers[j] for j in range(1,i)}
    packet=context()
    if i:packet['assignment']=answers[0].get(role,answers[0]['reason'])
    if prior:packet['proposals']=prior
    packet['decisionScope']='Retain a design draft only. Implementation is independently BLOCKED. M0-01 progress permits M0-02 design. SUP-01 is unverified. No option here can enable implementation, hardware or promotion. Review the combined draft including controls A-R and the risk register. Only design retention is in scope. Judge M0-02 against its backlog deliverables and SEC-01. Preserve every material design defect as a hold. Distinguish those from future implementation and deployment tests assigned to M0-05 through M0-15. Document both.'
    rules=p['roles'][role]['body']+'\nM0-02 advisory only. Never claim execution, agreement, authority or acceptance. Output structured proposals only. No links or private data. For design status use HOLD for any unresolved material risk in retaining the proposed design, CLEAR otherwise. State remaining implementation prerequisites explicitly. Use short plain sentences, under 32 words per field, under 20 for individual risk fields. Respect the schema limits. '+instructions[i]
    return dict(model=model,messages=[dict(role='system',content=rules),dict(role='user',content=g.encode(packet).decode())],format=schemas[i])
def validate(x,s):
    if s['type']=='object':
        g.exact(x,s['required'])
        for k,y in x.items():validate(y,s['properties'][k])
    else:
        g.clean(x,s.get('maxLength',40))
        need(len(x.strip())>=s.get('minLength',1) and x in s.get('enum',[x]),'invalid response')
        need(not re.search(r'/Users/|/Volumes/|https?://|-----BEGIN |gh[pousr]_[A-Za-z0-9]{12}',x),'unexpected output')
def blocks(a):
    reasons=[ROUTE[i][0]+' requested a hold' for i,x in enumerate(a) if 'HOLD' in (x.get('status'),x.get('disposition'))]
    for i in (0,1,2,3,4,5):
        if re.search(r'(?i)^(HOLD|VETO|REJECT)\b',str(a[i].get('reason',a[i].get('finding',''))).strip()):
            reasons.append(ROUTE[i][0]+' identified a blocker')
    for name in ('job','machine'):
        if 'UNKNOWN' not in a[3][name]:reasons.append(name+' missing explicit UNKNOWN')
    if len({a[4][k].casefold() for k in ('security','architecture','coverage')})!=3:reasons.append('repeated advice')
    if len(set(a[1]['tests'].values()))!=len(RISKS):reasons.append('duplicate tests')
    return reasons
def evidence(a):
    threats=['# ForgeMind M0-02 · SEC-01 · partial AT-23','SUP-01 unverified. Implementation blocked.','Proposed only. No tests executed or product decisions made.','## Assets and trust boundaries',a[3]['trustFlows'],LIMITS]
    for k,title in RISKS.items():
        row=a[2]['controls'][k]
        threats+=['## '+title]+[n.title()+' · '+v for n,v in sorted(row.items())]+['Proposed negative test · '+a[1]['tests'][k],'Evidence required · synthetic fixture, assertions and recording fake call log for '+k+'. Pending.']
    design=['# ForgeMind M0-02 · Interface proposal','Development only. No production adapter. '+LIMITS,
            '## MCP-04 response envelope','requestId, revision, typed result or error, warnings and evidence IDs. At most 50 entries within the 100 cap. Denials use a fresh correlation ID, UNKNOWN revision and empty lists. A timeout is never success.']
    for k,v in sorted(a[3].items()):
        design+=['## '+k]+([n+' · '+item for n,item in sorted(v.items())] if isinstance(v,dict) else [v])
    return {'m0-adr-proposals.md':baseline(),'m0-threat-model.md':'\n\n'.join(threats),'m0-interfaces.md':'\n\n'.join(design),'review.json':json.dumps(a,ensure_ascii=False,indent=2,sort_keys=True)}
def provider(name):
    need(type(name)==str and re.fullmatch('copilot/[a-zA-Z0-9._:-]{1,100}',name) and 'auto' not in name.lower(),'model identity')
    return name
def audit(rows,key,p):
    first=rows[0]
    need(first['event']=='started' and first['key']==key and first['release']==c.release() and first['mode']=='live' and first['channel']=='vscode-copilot','invalid origin')
    model=provider(first['model'])
    need(len(rows)==14 and rows[-1]['event']=='package','incomplete run')
    a=[];seen=set()
    for i,(role,stage) in enumerate(ROUTE):
        call,response=rows[2*i+1:2*i+3]
        grant=call['authorization']
        need(call['event']=='generation' and grant['nonce'] not in seen and permit.valid(grant,call['issued']) and grant['run']==key and grant['ordinal']==i and grant['build']==first['release'] and grant['role']==call['role']==role and grant['stage']==stage,'dispatch provenance')
        need(grant['input']==c.digest(request(p,i,a,model)) and response['event']=='response' and response['role']==role,'input or role mismatch')
        seen.add(grant['nonce'])
        validate(response['answer'],schemas[i])
        a.append(response['answer'])
    return a
def model(roots):
    p=g.preflight(roots)
    for path in [c.REPORTS,g.BASE/'packages',g.BASE/'private']:g.protected(path)
    logs=sorted(g.STORE.iterdir(),key=lambda x:x.stat().st_mtime_ns)
    need(logs,'no work yet')
    log=logs[-1];key=log.stem
    need(re.fullmatch('[0-9a-f]{32}\.jsonl',log.name),'record path')
    rows=[g.decode(b) for b in g.regular(log).splitlines()]
    need(rows[0]['key']==key,'work ID')
    release=c.digest([c.release(),key])
    m=dict(key=key,release=release,last=dict(key=key),evidence=c.digest(rows),eligible=False,state='Stopped',receipt=None,history=[x.stem for x in logs],provider=rows[0]['model'],time=rows[0]['time'])
    if rows[-1]['event']!='package':
        m['detail']='Incomplete or stopped. No decision available.'
        return m
    a=audit(rows,key,p)
    folder=g.BASE/'packages'/key
    g.protected(folder)
    docs=evidence(a)
    need(set(x.name for x in folder.iterdir())==set(docs),'unexpected package')
    for name,value in docs.items():
        need(g.regular(folder/name,True)==value.encode(),'changed draft')
    need(rows[-1]['digest']==c.digest(docs),'package digest')
    with closing(c.connect(c.DB)) as db:receipt=c.decision(db,release)
    issues=blocks(a)
    if receipt:need(receipt[1:3]==(m['evidence'],key) and not issues,'stale receipt')
    state=('Accepted' if receipt[3]=='ACCEPT' else 'Declined') if receipt else ('Hold' if issues else 'Ready for review')
    m.update(state=state,eligible=not issues and not receipt,answers=a,docs=docs,receipt=receipt,detail=' · '.join(issues) or 'Design review only. Implementation blocked pending SUP-01 verification.')
    return m
def render(m,form=''):
    esc=c.esc
    def section(title,text):
        return '<section><h2>'+esc(title)+'</h2>'+text+'</section>'
    def fields(x):
        return ''.join('<p><b>'+esc(k)+'</b> · '+esc(v)+'</p>' for k,v in x.items())
    out="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>ForgeMind · Compass design review</title><style>
body{background:#edf1ef;color:#162f40;font:17px/1.55 system-ui;margin:auto;max-width:970px;padding:3vw;overflow-wrap:anywhere}section,header,form{background:white;padding:clamp(16px,3vw,36px);border-radius:18px;margin-bottom:18px}header{color:white;background:#123447}small{color:#92edcf}h2,h1{line-height:1.18}h2,b{color:#076654}summary,button{cursor:pointer;font-weight:650;padding:10px}button{background:#09685e;color:white;border:0;border-radius:8px}pre{white-space:pre-wrap;font:inherit}label{display:block;padding:12px}input{font:inherit}</style>
<header><small>WALK 2.1.8　/　FORGEMIND　/　M0-02　/　INSPECTION ONLY</small><h1>"""+esc(m['state'])+'</h1><p>'+esc(m['detail'])+'</p><code>'+esc(m['key'])+'</code><p>'+esc(m['time'])+' · '+esc(m['provider'])+'</p></header>'
    if 'answers' in m:
        a=m['answers']
        out+=section('Implementation blocked · SUP-01','Probe previously flagged unverified development isolation. This draft cannot clear that hold. Verify separate identity, synthetic workspace, no production mounts, device routes or credentials before implementation. M0-01 permits design work only within the stated development boundary.')
        out+=section('Compass recommendation',fields(a[5]))+section('Sentinel review',fields(a[4]))
        out+=section('Six isolated requests','Compass → Probe → Bastion → Atlas → Sentinel → Compass'+fields(a[0])+fields({'Probe concern':a[1]['independentConcern'],'Bastion concern':a[2]['concern']}))
        for n in ['m0-interfaces.md','m0-adr-proposals.md','m0-threat-model.md']:
            out+=section(n,'<pre>'+esc(m['docs'][n])+'</pre>')
        out+=section('Owner decision','Accept retains this exact design package locally. Decline closes it. Defer leaves it pending. No change to ForgeMind, release, device or requirement status. Stop if any issue needs investigation.<p>Evidence · '+esc(m['evidence'])+'</p>'+('Receipt · '+esc(m['receipt'][3:5]) if m['receipt'] else 'No decision recorded.'))
        out+=form
        if not form and m['eligible']:out+=section('In VS Code','Use Walk Design: Final work decision (operator only). Verify the ID and digest. The private terminal code expires in 15 minutes.')
    return (out+section('Run history · oldest first','<br>'.join(map(esc,m['history'])))+'</html>').encode()
def snapshot(m):
    with tempfile.NamedTemporaryFile(dir=c.REPORTS,delete=False) as f:f.write(render(m))
    os.replace(f.name,c.REPORTS/('WORK-'+m['key']+'.html'))
