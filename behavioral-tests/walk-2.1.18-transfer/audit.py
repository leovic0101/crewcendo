"""Reconstruct a single accepted-for-review candidate offline. Never grant approval."""
import sys,json,tempfile
from pathlib import Path
H=Path.home()/'Documents/Codex/Walk-Copilot-2.1.18-1805'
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
    check(start['run']==r.name==review['run']=='0016956f75fa89d074e930f79777277200601fbb513c77493f2c835526c2e2cf' and start['build']==c.sha(c.read(B/'files.json'))=='f0d0b0689c28178b78c6b165988c734181923e817d34b65e76dbfb6201c28229')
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
    app=c.F/'apps/forgemind-lens'
    check(c.read(app/'rule.txt').decode().strip()==rule and c.sha(c.read(app/'Handoff-Lens.zip'))==m['archive'] and c.sha(c.read(app/runner.NAME))==m['page'])
    import subprocess,os
    subprocess.run([str(runner.NODE),"-e","const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),crypto=require('crypto')\nconst src=fs.readFileSync(process.env.HOME+'/.vscode/extensions/shared-copilot-local.walk-transfer-2.1.1805/extension.js','utf8')\nconst profile=require(process.env.Y+'/profile.json'),paths=profile.roots.map(x=>'/Volumes/dev/development/'+x)\nconst check=(mode)=>{\nlet reached=false\nconst workspace={isTrusted:true,workspaceFile:{scheme:'file',fsPath:paths[0]+'/'+profile.workspace},workspaceFolders:paths.map(fsPath=>({uri:{scheme:'file',fsPath}})),getConfiguration:()=>({get:()=>mode!=='hooks',inspect:()=>({defaultValue:true})})}\nif(mode==='root')workspace.workspaceFolders.reverse()\nconst f={...fs,readFileSync:(p,...args)=>{\nconst b=fs.readFileSync(p,...args)\nif(p.endsWith('/028-forgemind-transfer/tasks.md'))return Buffer.from(b.toString().replace('[x] T001','[ ] T001'))\nreturn mode==='drift'&&p===paths[0]+'/.github/copilot-instructions.md'?Buffer.concat([b,Buffer.from(' ') ]):b}}\nconst guard=src.slice(src.indexOf('const bin='),src.indexOf('function identity'))\nvm.runInNewContext(guard+'check({isCancellationRequested:false})',{vscode:{workspace,env:{}},fs:f,crypto,process:{getuid:()=>process.getuid(),env:{HOME:process.env.HOME}}},{timeout:4000})\n}\ncheck('pass');for(const [mode,issue] of [['drift',/project drift/],['root',/workspace/],['hooks',/hooks/]])assert.throws(()=>check(mode),issue)\nconsole.log('Installed guard passed local pins. Rejected modified policy, reversed roots, hooks disabled.')\n"],env=dict(os.environ,Y=str(V)),check=True,timeout=10)
    check(c.read(app/'install.py')==c.read(B/'install.py'))
    subprocess.run([str(runner.NODE),"-e","const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),url=require('node:url');\n(async()=>{const b=await chromium.launch({executablePath:process.argv[3]});try{\n const p=await b.newPage({offline:true}),errors=[];p.setDefaultTimeout(3000);\n p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push('external')});\n await p.goto(url.pathToFileURL(process.argv[4]).href)\n assert.match(await p.innerText('header'),/Inspection only.*A history never authorizes printing/)\n await p.fill('#query','changed');assert.equal(await p.locator('article').count(),2)\n await p.click('#reset');assert.match(await p.innerText('article:last-child'),/on hold/)\n assert.deepEqual(errors,[]);console.log('TR-02 viewer warning, changed file and hold shown')\n}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})\n","target",str(runner.PW),str(runner.CH),str(app/runner.NAME)],timeout=20,check=True)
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
        check(runner.package(rule,root,get('answer3')['text'],get('reviewed'))==m)
        check(runner.execute(root,m,rule,get('answer5')['text'])==report)
    done={};revs=[];tokens=set();prior=start['revision'];journal=c.read(c.J).splitlines(keepends=True)
    for i,role in enumerate(permit.ROUTE):
        g=get('grant%d'%i);a=get('answer%d'%i);text=a['text']
        if i>=9:done['receipts']=[dict(sequence=j+1,source=permit.ROUTE[j],target=permit.ROUTE[j+1],revision=v) for j,v in enumerate(revs)]
        if i==3:
            done['reviewed']=get('reviewed')
            check(done['reviewed']==runner.reviewed(rule)==dict(archive_sha256=m['archive'],page_sha256=m['page']))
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
        check(e['from']==role and e['to']==permit.ROUTE[i+1] and e['evidence']=='Walk2118-'+r.name[:12]+'-'+str(i+1)+' · '+a['sha'][:16])
        j,=[n for n,line in enumerate(journal) if json.loads(line)==e]
        check(c.sha(b''.join(journal[:j+1]))==rec['journal'])
        page=c.read(r/('map%d.html'%i))
        check(rec['page']==c.sha(page) and rec['prior']==prior and e['evidence'].encode() in page)
        prior=rec['revision'];revs.append(prior)
        check(prior==json.loads(page.split(b'id="snapshot">')[1].split(b'</script>')[0])['revision'])
    check(review['state']=='pending human review' and review['revision']==prior and review['route']==permit.ROUTE and len(set(revs))==18 and review['summary'].startswith(text))
    print('Verified',r.name[:12],start['model'],m['archive'],revs)
def challenges():
    from unittest.mock import patch
    from io import TextIOWrapper,BytesIO
    import test_delivery as test
    # No VS Code, model or external workspace mutation. Real local filesystem.
    with tempfile.TemporaryDirectory() as t:
        path=Path(t).resolve()
        policy=path/'policy.md'
        policy.write_text('synthetic')
        (path/'inputs.json').write_text(json.dumps({str(policy):c.sha(policy.read_bytes())}))
        with patch.object(c,'B',path):
            check(c.inputs()[str(policy)]=='synthetic')
            policy.write_text('modified')
            request=json.dumps(dict(request='T001 '+c.OBJECTIVE)).encode()
            with patch('sys.stdin',TextIOWrapper(BytesIO(request))),patch.object(c,'send') as send:
                try:c.session('copilot/test','a'*64)
                except ValueError as exc:check(str(exc)=='pinned input changed')
                else:raise AssertionError('changed policy accepted')
                send.assert_not_called()
    print('PASS real disposable policy change denied before model access')
    for stage in ('append','map','refresh','receipt'):
        original=c.publish if stage=='append' else c.render.save if stage=='map' else c.product.refresh if stage=='refresh' else c.store
        owner,name={'append':(c,'publish'),'map':(c.render,'save'),'refresh':(c.product,'refresh'),'receipt':(c,'store')}[stage]
        seen=[]
        def fail(*args,**kw):
            result=original(*args,**kw)
            if c.F!=c.S and c.J.exists() and (stage!='receipt' or args[0]=='receipt0.json'):
                check(len(c.J.read_text().splitlines())==1)
                check(not (c.STATE/'review.json').exists())
                check(len(list(c.STATE.glob('grant*.json')))==1)
                seen.append((c.J.read_bytes(),(c.STATE/'receipt0.json').exists()))
                raise OSError('simulated loss')
            return result
        with patch.object(owner,name,fail):
            try:test.Checks().flow(False)
            except OSError as exc:check(str(exc)=='simulated loss')
            else:raise AssertionError(stage)
        check(len(seen)==1 and seen[0][1]==(stage=='receipt'))
        print('PASS interrupted after',stage,'one journal event, no next grant or review')

if __name__=='__main__':
    challenges()
    audit()
