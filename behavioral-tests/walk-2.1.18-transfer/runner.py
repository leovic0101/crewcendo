"""Fixed packaging and test capabilities. Never evaluate model text."""
import re,ast,base64,io,json,hashlib,zipfile,subprocess,tempfile
from pathlib import Path
B=Path(__file__).resolve().parent
NODE=Path('/opt/homebrew/bin/node').resolve()
PW=Path.home()/'juriscope/juriscope/src/Juriscope.Tools.Scraper/bin/Debug/net10.0/.playwright/package'
CH=Path.home()/'Library/Caches/ms-playwright/chromium_headless_shell-1200/chrome-headless-shell-mac-arm64/chrome-headless-shell'
NAME='Handoff-Lens.html'
EXPECTED=dict(matrix=48,boundaries="500 events in order at 1 MiB",recovery="filters preserved, latest selection wins",example=8,probe=4,received=2,sent=2,intersection=1,evidence=True,empty=0,reset=8,literal=True,rejected=4,fits320=True,fits1280=True,reload=8,storage=0,errors=[])
def need(ok):
    if not ok:raise ValueError('delivery check failed')
def sha(b):return hashlib.sha256(b).hexdigest()
def expression(rule):
    need(len(rule)<300 and re.fullmatch(r'[a-z &|()]+',rule))
    node=ast.parse(rule.replace('&&',' and ').replace('||',' or '),mode='eval').body
    def emit(n):
        if type(n)==ast.Name:
            need(n.id in 'all sender receiver both incoming outgoing found'.split())
            return n.id
        need(type(n)==ast.BoolOp and type(n.op) in (ast.And,ast.Or))
        return '('+(' && ' if type(n.op)==ast.And else ' || ').join(map(emit,n.values))+')'
    return emit(node)
def assemble(rule):
    html=(B/'lens.html').read_text().replace('@RULE@',expression(rule))
    data=json.dumps(json.loads((B/'sample.json').read_text()),ensure_ascii=True).replace('<','\\u003c')
    html=html.replace('@DATA@',data)
    script=html.split('<script>')[1].split('</script>')[0]
    result=html.replace('@HASH@',base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()).encode()
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w') as z:
        info=zipfile.ZipInfo(NAME);info.external_attr=0o100644<<16
        z.writestr(info,result)
    return buf.getvalue(),result
from install import install
BASELINE='3909812ca7b1fc554b07ce3b25a39e7a7fefd43a2b87efc83acec775a26f652e'
BROWSER_TEST='0008c2a9a4451f25dcc6d6135b9cdaa4c3e0203c533c03ad444305e7470d292b'
def trusted_baseline(path):
    need(not path.is_symlink() and path.is_file())
    b=path.read_bytes()
    need(sha(b)==BASELINE)
    return b
def browser(dest,digest):
    need(sha((B/'browser.cjs').read_bytes())==BROWSER_TEST)

    need(sha(dest.read_bytes())==digest)
    p=subprocess.run([str(NODE),str(B/'browser.cjs'),str(PW),str(CH),str(dest),digest],cwd='/',env={'PATH':'/usr/bin:/bin','HOME':str(Path.home())},capture_output=True,timeout=25)
    need(p.returncode==0 and sha(dest.read_bytes())==digest)
    return json.loads(p.stdout)
def reviewed(rule):
    blob,page=assemble(rule)
    return dict(archive_sha256=sha(blob),page_sha256=sha(page))
def package(rule,root,command,pins):
    need(command in ('BUILD A B','BUILD B A'))
    blob,page=assemble(rule);digest=sha(blob)
    need(pins==dict(archive_sha256=digest,page_sha256=sha(page)))
    previous=root/'previous'
    previous.mkdir(mode=0o700)
    fallback=trusted_baseline(B/'baseline.html')
    need(fallback!=page)
    (previous/NAME).write_bytes(fallback)
    before=browser(previous/NAME,BASELINE)
    need(before==EXPECTED)
    with (root/'Handoff-Lens.zip').open('xb') as out:out.write(blob)
    for label in command.split()[1:]:
        duplicate,source=assemble(rule)
        need(duplicate==blob and source==page)
        dest=install(root/'Handoff-Lens.zip',root/label,digest)
        try:install(root/'Handoff-Lens.zip',root/label,digest)
        except FileExistsError:pass
        else:raise ValueError('overwrite')
        need(dest.read_bytes()==page)
    (root/'tampered.zip').write_bytes(blob+b'!')
    try:install(root/'tampered.zip',root/'bad',digest)
    except ValueError:pass
    else:raise ValueError('tamper')
    need((previous/NAME).read_bytes()==fallback and not (root/'bad').exists())
    return dict(prior_sha256=sha(fallback),before=before,rollback='Side by side. Reopen previous after both tests.',command=command,archive=digest,page=sha(page),bytes=len(page),installs=2,overwrite='refused',tamper='refused')
def verify(root,meta,rule):
    blob,page=assemble(rule)
    need((root/'Handoff-Lens.zip').read_bytes()==blob and sha(blob)==meta['archive'] and sha(page)==meta['page'])
    for label in 'AB':
        d=root/label
        need(d.resolve()==d and list(d.iterdir())==[d/NAME] and not (d/NAME).is_symlink() and (d/NAME).read_bytes()==page)
def execute(root,meta,rule,command):
    need(command in ('TEST A B','TEST B A'))
    results={}
    for label in command.split()[1:]:
        verify(root,meta,rule)
        dest=root/label/NAME
        results[label]=browser(dest,meta['page'])
    verify(root,meta,rule)
    need(meta['prior_sha256']==BASELINE)
    after=browser(root/'previous'/NAME,BASELINE)
    need(after==meta['before']==EXPECTED)
    return dict(command=command,results=results,page=meta['page'],reopened_previous=after)
def check(report):
    need(set(report['results'])==set('AB'))
    for x in report['results'].values():need(json.dumps(x,sort_keys=True)==json.dumps(EXPECTED,sort_keys=True))
