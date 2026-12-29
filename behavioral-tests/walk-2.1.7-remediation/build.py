import json,sys,os,hashlib,sqlite3,zipfile,stat
from pathlib import Path
here=Path(__file__).resolve().parent
home=Path.home()/'Documents/Codex'
local=len(sys.argv)>2 and sys.argv[2]=='local'
old=home/('Walk-Local-2.1.6' if local else 'Walk-Dispatch-2.1.7')
base=home/('Walk-Local-2.1.6-m6' if local else 'Walk-Copilot-2.1.7-728')
def need(x):
    if not x:raise ValueError('unexpected release input')
def digest(b):return hashlib.sha256(b).hexdigest()
def build():
    src=old/'bin'
    raw=(src/'files.json').read_bytes()
    need(digest(raw)==('cbfa509cc779f5d09f1d9a285ac38a93771ff4bca4434551a2a0200e9a8be1ba' if local else '32f7f475bee3fc5a48cb9664cc411d4c983ef8e35d102f78c5592d3abbb74f9c'))
    files={}
    for name,h in json.loads(raw).items():
        content=(src/name).read_bytes()
        need(digest(content)==h)
        files[name]=content
    pins=json.loads(files['inputs.json'])
    root=Path('/Volumes/dev/development')
    fm=root/'forgemind/specs/001-local-print'
    changes={fm/'verify.py':'604629ef11d5114bb49577f2a17d2e3f703588f157e229d60f8802fed210da17',fm/'test_verify.py':'e30efc4aee86d253ddd8516a0e2b9ed7b9629730a13104ae30e770f3478b8549',root/'shared-copilot/.vscode/tasks.json':'f4f059cd9cadd5500f0fe08054d008ab8b5482a77545a2700f1202221c917acd'}
    for name,h in pins.items():
        path=Path(name)
        pins[name]=changes.get(path,h)
        need(path.resolve()==path and digest(path.read_bytes())==pins[name])
    def change(name,old,new):
        need(files[name].count(old)==1)
        files[name]=files[name].replace(old,new)
    updated=(json.dumps(pins,indent=2,ensure_ascii=False)+'\n').encode()
    change('guard.py',digest(files['inputs.json']).encode(),digest(updated).encode())
    files['inputs.json']=updated
    change('guard.py',old.name.encode(),base.name.encode())
    import ast
    source=files['source.py'].decode()
    original=source.split('HASHES=')[1].splitlines()[0]
    hashes=ast.literal_eval(original)
    global evidence
    evidence={name:(old/'evidence'/name).read_bytes() for name in hashes}
    need(all(digest(b)==hashes[name] for name,b in evidence.items()))
    evidence['previous.py']=evidence['candidate.py']
    evidence['candidate.py']=(fm/'verify.py').read_bytes()
    tests=(fm/'test_verify.py').read_bytes()
    need(digest(tests)==changes[fm/'test_verify.py'] and digest(evidence['candidate.py'])==changes[fm/'verify.py'])
    evidence['tests.txt']=tests[tests.index(b'class MatrixAgreement'):tests.index(b'if __name__')]
    evidence['suite.txt']=(here/'suite.txt').read_bytes()
    need(digest(evidence['suite.txt'])=='2929eeeced752a9c798806eb25706c7b1aba32f2a0cbf37d0eb0c5fe51135df5')
    change('source.py',original.encode(),repr({k:digest(v) for k,v in evidence.items()}).encode())
    change('source.py',b'd2124f63a230714304ee21861e4cf0d741d79f368d84a185bb3c69864a293971',digest(tests).encode())
    change('source.py',b'run.testsRun==4',b'run.testsRun==9')
    change('source.py',b'Four installed',b'Nine installed')
    change('source.py',b'dict(before=matrix_text(prior),after=',b"dict(before=matrix_text(prior),previousHeldVersion=matrix_text(read('previous.py')),after=")
    change('source.py',b'The repeated-header test failed on a second unsupported mode with a duplicated body. The revised source checks heading count before dictionary conversion. Repeated-mode and unrelated-heading controls now pass.',b'The held version passed a blank-mode duplicate and misplaced scenario text. Compare the canonical heading handling against the previous version. Nine installed regression methods ran, including malformed duplicates and misplaced scenarios for all 31 cases. Matching escaped pipes and fenced examples should pass, while scenario drift must fail. ForgeMind uses a strict top-level template. Each case has a canonical level-three heading and a single-line scenario followed by a blank line or EOF. Intervening headings at any level terminate ownership.')
    change('center.py',b'Ran 4 tests',b'Ran 9 tests')
    change('flow.py',b'4 regression tests',b'9 regression tests')
    if not local:
        files['intake.py']=(here/'intake.py').read_bytes()
        for name in ['broker.py','permit.py']:files[name]=(here/name).read_bytes()
        guard=files['guard.py']
        files['guard.py']=guard[:guard.index(b'def exchange(')]+(here/'bridge.py').read_bytes()+guard[guard.index(b'def obj('):]
        change('guard.py',b"MODEL='gpt-oss:20b'",b"MODEL='unbound'")
        change('guard.py',b"        model_check(exchange()['models'])",b"        need(MODEL.startswith('copilot/'),'missing provider')")
        change('flow.py',b'Walk Guard:',b'Walk Team:')
        change('flow.py',b'INDEPENDENT CONTROLLER</small>',b'COPILOT TEAM</small>')
        change('planner.py',b"    probe=ask('Probe',packet,",b"""    import source
    packet['implementation']=source.matrix_text(source.a.source(source.a.FEATURE/'verify.py'))
    packet['fixtures']=['prepend a duplicate AT-29 with empty mode before the first case','move the scenario line under an unrelated level-three heading']
    probe=ask('Probe',packet,""")
        change('planner.py',b"NONE if equal.',g.obj(missing=choice(ids+['NONE']))",b"NONE if equal. Also inspect the supplied verifier independently. Predict the outcome for each fixture and explain how to test it. Use REJECT_BOTH if both are invalidated by this code, otherwise INVESTIGATE.',g.obj(missing=choice(ids+['NONE']),prediction=choice(['REJECT_BOTH','INVESTIGATE']),testPlan=g.STR)")
        change('planner.py',b"    candidate=draft",b"    need(probe['prediction']=='REJECT_BOTH','independent parser concern')\n    candidate=draft")
        change('planner.py',b"partial, or STOP.',g.obj(restore=choice(ids+['STOP']))",b"partial, or STOP. Also inspect how the implemented parser handles each fixture. Describe the two implementation changes with their effect. Use STOP if either defect remains.',g.obj(restore=choice(ids+['STOP']),implementationReview=g.STR)")
        change('flow.py',b"        for role,details in [('Trace review",b"        for role,details in [('Independent verifier check',v['responses']['Probe']),('Implementation review',v['responses']['Forge']),('Trace review")
    files['files.json']=(json.dumps({k:digest(v) for k,v in files.items()},indent=2)+'\n').encode()
    return files
def write(p,b):
    with p.open('xb') as fp:fp.write(b)
    p.chmod(0o400)
def main(op):
    os.umask(0o077)
    files=build()
    if op=='install':
        base.mkdir(mode=0o700)
        for name in ['bin','private','evidence','reports','records','packages','tools']:(base/name).mkdir(mode=0o700)
        for k,v in files.items():write(base/'bin'/k,v)
        for k,b in evidence.items():write(base/'evidence'/k,b)
        for k in ['build.py','suite.txt','bridge.py','package.json','extension.js','intake.py','schema.sql','test_chat.py','audit.py','broker.py','permit.py']:write(base/'tools'/k,(here/k).read_bytes())
        db=sqlite3.connect(base/'private/decisions.db')
        db.execute((here/'schema.sql').read_text());db.commit();db.close()
    for k,v in files.items():
        p=base/'bin'/k
        need(p.resolve()==p and p.read_bytes()==v and stat.S_IMODE(p.stat().st_mode)==0o400)
    for k,v in evidence.items():need((base/'evidence'/k).read_bytes()==v)
    pin=digest(files['files.json'])
    if op=='install' and not local:
        js=(here/'extension.js').read_text().replace('BUILD_DIGEST',pin)
        with zipfile.ZipFile(base/'walk-team-2.1.7.vsix','x',compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr('extension/package.json',(here/'package.json').read_bytes())
            z.writestr('extension/extension.js',js)
            z.writestr('[Content_Types].xml','''<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="json" ContentType="application/json"/><Default Extension="js" ContentType="application/javascript"/><Default Extension="vsixmanifest" ContentType="text/xml"/></Types>''')
            z.writestr('extension.vsixmanifest','''<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="walk-team" Version="2.1.728" Publisher="shared-copilot-local"/><DisplayName>Walk Team for ForgeMind</DisplayName><Description>Local guarded chat</Description><Categories>Other</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.100.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>''')
    print(pin)
if __name__=='__main__':main(sys.argv[1])
