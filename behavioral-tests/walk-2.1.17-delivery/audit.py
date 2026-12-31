"""Reconstruct a single accepted-for-review candidate offline. Never grant approval."""
import sys,json,tempfile
from pathlib import Path
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.17-1709'
V=Path(__file__).resolve().parent
B=H/'bin'
sys.path.insert(0,str(B))
import controller as c,runner,permit
def check(ok):
    if not ok:raise ValueError('receipt mismatch')
def fail_write(actual):
    def guarded(path,mode='r',*args,**kwargs):
        if mode=='xb':raise OSError('simulated interruption')
        return actual(path,mode,*args,**kwargs)
    return guarded
def audit():
    r,=list((H/'private').iterdir())
    def get(n):return json.loads(c.read(r/(n+'.json')))
    start=get('start');scope=get('scope');review=get('review')
    check(start['run']==r.name==review['run']=='e22aa791661b74c630bd26dd76205f68c6ce334d6a9d519abe7ae0af93680d62' and start['build']==c.sha(c.read(B/'files.json'))=='c72d707fa15ef9b2dff87e58654ef024c2bee8c0bd01164071f8be271e2224c1')
    for name,h in json.loads(c.read(B/'files.json')).items():
        check(c.sha(c.read(B/name))==h)
        if (V/name).exists():check(c.sha(c.read(V/name))==h)
    data={}
    for name,h in json.loads(c.read(B/'inputs.json')).items():
        path=Path(name);b=c.read(path)
        if path==c.D/'tasks.md':b=b.replace(b'[x] T001',b'[ ] T001',1)
        check(c.sha(b)==h)
        data[name]=b.decode()
    check(get('preflight')==c.preflight())
    rule=get('answer1')['text'];m=get('package');report=get('measurements')
    check(m==review['package'] and report['page']==m['page'] and review['digest']==c.sha(c.read(r/'measurements.json')))
    runner.verify(r,m,rule);runner.check(report)
    app=c.F/'apps/handoff-lens'
    check(c.read(app/'rule.txt').decode().strip()==rule and c.sha(c.read(app/'Handoff-Lens.zip'))==m['archive'] and c.sha(c.read(app/runner.NAME))==m['page'])
    import subprocess
    check(c.read(app/'install.py')==c.read(B/'install.py'))
    for script,expected,args in [
        ('usability.cjs','2fbd5d0f4012488b2bd750bb36ea78cd5d254f67dfa8acffae9bb7a8a8d049b0',[]),
        ('deep.cjs','90818969c66130cb4fb44f4b2c05ceafd85a228154e9bf9636dd1366155ae459',[str(B/'sample.json')]),
        ('verify17.cjs','71cd1e5b4ed0fbf8a61e989451e92aa76f92450aa5597281c7c2149b860d1493',[str(c.J),r.name[:12]])]:
        check(c.sha(c.read(V/script))==expected)
        subprocess.run([str(runner.NODE),str(V/script),str(runner.PW),str(runner.CH),str(app/runner.NAME),*args],timeout=45,check=True)
    from unittest.mock import patch
    with tempfile.TemporaryDirectory() as t:
        scratch=Path(t).resolve()
        prev=scratch/'previous'
        prev.write_bytes(c.read(B/'baseline.html'))
        target=scratch/'partial'
        with patch.object(Path,'open',autospec=True,side_effect=fail_write(Path.open)):
            try:runner.install(app/'Handoff-Lens.zip',target,m['archive'])
            except OSError as exc:check(str(exc)=='simulated interruption')
            else:raise ValueError('write failure not detected')
        check(target.is_dir() and not list(target.iterdir()))
        try:runner.install(app/'Handoff-Lens.zip',target,m['archive'])
        except FileExistsError:pass
        else:raise ValueError('partial directory reused')
        installed=runner.install(app/'Handoff-Lens.zip',scratch/'fresh',m['archive'])
        check(c.sha(prev.read_bytes())==runner.BASELINE and c.sha(installed.read_bytes())==m['page'])
        print('Verified failed write, refused partial destination, prior copy intact and clean recovery')
    with tempfile.TemporaryDirectory() as t:
        root=Path(t).resolve()
        check(runner.package(rule,root,get('answer3')['text'])==m)
        check(runner.execute(root,m,rule,get('answer5')['text'])==report)
    done={};revs=[];tokens=set();prior=start['revision'];journal=c.read(c.J).splitlines(keepends=True)
    for i,role in enumerate(permit.ROUTE):
        g=get('grant%d'%i);a=get('answer%d'%i);text=a['text']
        if i>=9:done['receipts']=[dict(sequence=j+1,source=permit.ROUTE[j],target=permit.ROUTE[j+1],revision=v) for j,v in enumerate(revs)]
        prompt=c.brief(data,role,done,scope)
        check(g['input']==c.sha(prompt.encode()) and g['model']==start['model'] and g['build']==start['build'])
        check(g['token'] not in tokens and g['tools']==[] and g['index']==g['receipts']==i and g['route']==permit.ROUTE[:i+1])
        tokens.add(g['token'])
        check(g['run']==r.name and a['role']==role==g['role'] and c.sha(text.encode())==a['sha'])
        if role=='Probe':check(rule not in prompt and scope['objective'] not in prompt and '"record"' not in prompt)
        if i==1:done['rule']=rule
        if i==3:done['package']=m
        if i==5:done['observations']=report
        if i==7:
            check(text.splitlines()[0]=='PASS')
            done['diagnosis']=text
        if i>=9 and i%2:
            check(text.splitlines()[0]=='REVIEW')
            done[role]=text
        if i==18:
            check(c.terminal(text));break
        if role=='Compass':check(text=='SUGGEST '+permit.ROUTE[i+1])
        rec=get('receipt%d'%i);e=rec['event']
        check(e['from']==role and e['to']==permit.ROUTE[i+1] and e['evidence']=='Walk2117-'+r.name[:12]+'-'+str(i+1)+' · '+a['sha'][:16])
        j,=[n for n,line in enumerate(journal) if json.loads(line)==e]
        check(c.sha(b''.join(journal[:j+1]))==rec['journal'])
        page=c.read(r/('map%d.html'%i))
        check(rec['page']==c.sha(page) and rec['prior']==prior and e['evidence'].encode() in page)
        prior=rec['revision'];revs.append(prior)
        check(prior==json.loads(page.split(b'id="snapshot">')[1].split(b'</script>')[0])['revision'])
    check(review['state']=='pending human review' and review['revision']==prior and review['route']==permit.ROUTE and len(set(revs))==18 and review['summary'].startswith(text))
    print('Verified',r.name[:12],start['model'],m['archive'],revs)
if __name__=='__main__':audit()
