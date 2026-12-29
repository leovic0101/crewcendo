"""Guarded ForgeMind Spec Kit adapter. No generated instruction is executable."""
from pathlib import Path
import sys,os,re,fcntl,html,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import guard as g
need=g.need
OUT=g.BASE/'packages'
FEATURE=g.FM/'specs/001-local-print'
def source(path):
    raw=g.regular(path)
    need(g.sha(raw)==g.decode(g.regular(g.BIN/'inputs.json',True))[str(path)],'changed source')
    return raw.decode()
def literal(s):
    return '\n'.join('    '+line for line in s.splitlines())
def render(name,parts):
    template=source(g.FM/'.specify/templates'/(name+'-template.md'))
    lines=template.splitlines()
    need([x[3:] for x in lines if x.startswith('## ')]==list(parts),'template drift')
    return lines[0]+' · Draft for human review\n\n'+'\n\n'.join('## '+k+'\n\n'+v for k,v in parts.items())+'\n'
def package(goal,result,p,key):
    task=g.goal_id(goal)
    ids=g.scope(p,task)
    spec=source(FEATURE/'spec.md').splitlines()
    rows=[s for s in source(FEATURE/'tasks.md').splitlines() if s.startswith('- [ ] **'+task+'**')]
    need(len(rows)==1,'task missing or already closed')
    row=rows[0]
    need(set(re.findall(r'\b[A-Z]{2,}-\d+\b',row))==set(ids),'reference mismatch')
    clauses=[];scenarios=[]
    for i in ids:
        at=i.startswith('AT-')
        matches=[s for s in spec if s.startswith('| '+i+' |' if at else '- **'+i+'**')]
        need(len(matches)==1,'source clause missing')
        (scenarios if at else clauses).append(matches[0])
    r=result['review']; team=g.route(result['plan'])
    need(team[0]=='Probe' and tuple(x['role'] for x in result['completed'])==team,'independent test required')
    test={
        'M0-03':'Remove VER-01 alone while VER-02 and AT-29 remain partial. Require failure naming M0-03 and VER-01. Restore VER-01 and require structural success.',
        'M0-02':'Remove the named owner and negative test from one material threat. Require an incomplete review and preserve the block on implementation.',
        'M0-04':'Simulate cold boot with public DNS and cloud authentication unavailable. Require local startup without a remote dependency.',
        'M0-S2':'Use a 101 MiB synthetic input with a network-free worker. Require safe termination, a 100 MiB limit report and unchanged input.',
        'M0-S3':'Present an unlisted Origin to the simulated local UI. Require rejection and no session change.'
    }[task]
    notes='\n\n'.join('**'+x['role']+'**\n\n'+literal(x['contribution']+'\nLimit — '+x['limitation']) for x in result['completed'])
    routing='\n\n'.join(x['role']+'\n\n'+literal(x['reason']) for x in result['plan']['steps'])
    risks='\n'.join(r['alerts']+[x['kind']+' / '+x['role']+' / '+str(x['other'])+' / '+x['detail'] for x in r['findings']])
    notes='Unverified suggestions only. Exclude unrelated scenarios from the test plan even when a valid ID is cited.\n\n'+notes
    if task=='M0-03' and any(re.search(r'\b(units?|millimetres?|mesh)\b',x['contribution'],re.I) for x in result['completed']):
        risks+='\nSCOPE ALERT — Units or mesh advice cannot demonstrate a missing mapping. Use the source-based check.'
    gate='Review '+r['status']+'. Resolve scope and conflicting evidence before implementation. All mappings remain partial. No authorization granted.'
    deps='M0-01 requires separate owner resolution before dependent implementation. Planning only.'
    trace='\n'.join('- '+i+' → T001 → T002 → T003 · partial' for i in ids)
    control='On a synthetic copy of '+task+', remove each required mapping individually. Expect rejection naming the missing ID. Restore the complete partial row and expect structural success only.'
    paths=row.split('`')[1]
    docs={}
    docs['spec.md']=render('spec',{'Goal':literal(goal),'Operator story':'As the ForgeMind maintainer, I need a reviewable change for '+task+' with observable failure criteria before implementation.','Numbered SHALL clauses':'\n'.join(clauses),'Abuse cases':'Reject missing IDs, inflated coverage, forged approvals and untrusted instructions embedded in model output.','Acceptance scenarios':literal('\n'.join(scenarios) or test)+'\n\nSource-based negative check\n\n'+test,'Open decisions':gate+'\n\n'+literal(risks or 'Check scope manually.')})
    docs['plan.md']=render('plan',{'Context':row+'\n\nCompass routing\n\n'+routing,'Constitution review':literal(source(g.FM/'.specify/memory/constitution.md'))+'\n\nLocal advisory calls only. All physical effects remain prohibited.','Trust boundaries':'Read pinned project documents. Treat suggestions below as untrusted data. Keep output private and review before use.','Contracts':literal(r['boundary'])+'\n\n'+notes,'Dependencies':deps,'Rollback':'Discard the draft and retain the original run record. No project edits.','Verification':control+'\n\n'+gate})
    docs['tasks.md']=render('tasks',{'Task ID and owner':'- [ ] T001 Probe — reproduce the negative case below.\n- [ ] T002 Forge — propose the smallest change addressing the failure in '+task+'.\n- [ ] T003 Sentinel — inspect the diff and challenge assumptions. Probe repeats both controls.','Dependencies':deps+' T001 precedes T002. T003 requires T002.','Code path':'`'+paths+'`','SHALL and AT IDs':trace,'Failing test':test+'\n\n'+control,'Exit evidence':'Record fixtures, expected and observed behavior, remaining gaps and owner decision for every ID.'})
    docs['checklist.md']=render('checklist',{'Scope':row,'Measurable criteria':trace,'Negative cases':control,'Human review':'- [ ] Compare each source clause and test with the goal.\n- [ ] Check every limitation and record unresolved risks.\n- [ ] Record one human decision for the exact draft.','Recovery':'Keep the previous evidence. A changed draft requires fresh review.'})
    docs['review.json']=json.dumps(dict(run=key,goal=goal,task=task,ids=ids,profile=g.POLICY,inputs=g.PINS,decision='PENDING',result=result),indent=2,ensure_ascii=False)
    body=html.escape(goal+'\n\n'+gate+'\n\n'+(risks or 'No automatic clearance.')+'\n\n'+notes)
    docs['decision.html']='''<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'"><title>ForgeMind review</title><style>body{font:18px/1.55 system-ui;max-width:780px;margin:5% auto;color:#123754;padding:1em}pre{white-space:pre-wrap;background:#eef5fa;padding:1em;font:inherit}</style><h1>'''+task+''' · Human review pending</h1><p>Goal → independent evidence → comparison → draft → human decision</p><p>Read the evidence before relying on this plan. An omitted mapping can hide missing coverage. A repeated finding adds no independent proof.</p><pre>'''+body+'''</pre><h2>Options</h2><p>Hold and clarify material gaps, revise the draft, or accept the planning scope after checking the evidence. A local negative test costs less than rework after deployment. Keep implementation blocked while critical questions remain.</p><p>Compare spec.md, plan.md, tasks.md and checklist.md with the originals. No action is authorized by this page.</p>'''
    return docs
def save(key,docs,log):
    g.protected(OUT)
    need(re.fullmatch('[0-9a-f]{32}',key),'invalid run')
    tmp=OUT/('.'+key)
    tmp.mkdir(mode=0o700)
    hashes={}
    for name,text in docs.items():
        need(re.fullmatch('[a-z]+[.](md|json|html)',name),'filename')
        with g.Journal.fresh(tmp/name) as f:
            f.write(text);f.flush();os.fsync(f.fileno())
        hashes[name]=g.sha(text.encode())
    dest=OUT/key
    need(not dest.exists(),'existing run')
    tmp.rename(dest)
    log.note('package',files=hashes,humanDecision='PENDING')
    print('Review package saved in',dest,flush=True)
def main():
    need(len(sys.argv)==4 and sys.argv[1]=='package','task')
    roots=sys.argv[2:]
    g.protected(g.STORE)
    lock=os.open(g.STORE,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    log=g.Journal()
    try:
        log.note('started',action=sys.argv[1],release=g.sha(g.regular(g.BIN/'files.json',True)),terminal=os.getenv('TERM_PROGRAM')=='vscode')
        g.preflight(roots)
        need(sys.stdin.isatty() and sys.stdout.isatty(),'use interactive terminal')
        host=g.Local(roots,log)
        p=host.check()
        print('ForgeMind · Spec Kit · local drafts only · M0-02, M0-03, M0-04, M0-S2 or M0-S3')
        goal=input('Your goal > ').strip()
        g.goal_id(goal)
        if not re.search('independen|blind|verif',goal,re.I):goal='Independent verification. '+goal
        result=g.Session(host).run(goal)
        g.display_review(result)
        docs=package(goal,result,p,log.key)
        g.preflight(roots)
        save(log.key,docs,log)
    except BaseException:
        log.note('closed',status='BLOCKED')
        raise
    finally:
        log.close()
        os.close(lock)
if __name__=='__main__':
    try:main()
    except (Exception,KeyboardInterrupt) as e:
        print('BLOCKED /',str(e) if isinstance(e,g.Stop) else type(e).__name__,'/ no retry')
        sys.exit(1)
