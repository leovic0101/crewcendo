"""ForgeMind Verify offline evidence preflight, Python 3.9+. No network or device access."""
import argparse, datetime, hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def matrix(root):
    spec = (root/'spec.md').read_text()
    guide = (root/'VALIDATION.md').read_text()
    ids = re.findall(r'^- \*\*([A-Z]+-\d+)\*\*', spec, re.M)
    rows = re.findall(r'^\| (AT-\d+) \| ([^|]+)\|', spec, re.M)
    modes = re.findall(r'^### (AT-\d+) · (AUTO|HYBRID|MANUAL)$', guide, re.M)
    require(ids and len(ids)==len(set(ids)), 'missing or duplicate requirements')
    require(rows and len(rows)==len(dict(rows)), 'missing or duplicate tests')
    require(len(modes)==len(dict(modes)) and set(dict(rows))==set(dict(modes)), 'guide mismatch')
    require(set(ids)==set(' '.join(x for _,x in rows).split()), 'orphan or unknown requirement')
    # Compare scenarios by ID, independent of section order.
    sections = re.split(r'^### (AT-\d+) · [^\n]+$', guide, flags=re.M)
    require(len(sections[1::2]) == len(modes), 'unexpected or duplicate scenario heading')
    bodies = dict(zip(sections[1::2], sections[2::2]))
    for case_id, _ in rows:
        spec_texts = [line.split('|')[3].strip() for line in spec.splitlines()
                      if line.startswith(f'| {case_id} |') and line.count('|') == 4]
        guide_texts = [line[len('**Scenario and expected result**'):].strip()
                       for line in bodies[case_id].splitlines()
                       if line.startswith('**Scenario and expected result**')]
        require(len(spec_texts)==1 and spec_texts[0], f"{case_id}: spec_text missing or empty")
        require(len(guide_texts)==1 and guide_texts[0], f"{case_id}: guide_text missing or empty")
        require(spec_texts[0]==guide_texts[0], f"{case_id}: spec and guide texts differ")
    return {k:(dict(modes)[k], v.split()) for k,v in rows}

def template(root, build):
    out = dict(build=build, baseline={n:digest((root/n).read_bytes()) for n in
               ['spec.md','VALIDATION.md','verify.py']}, cases={})
    for case,(mode,ids) in matrix(root).items():
        row = dict(mode=mode, requirements=ids)
        if mode!='MANUAL':
            row['automation']=dict(result='PENDING',file='',sha256='')
        if mode!='AUTO':
            row['human']=dict(reviewer='',reproducer='',utc='',actual='',rationale='',
                file='',sha256='',audit_id='',decisions={i:'PENDING' for i in ids})
        out['cases'][case]=row
    return out

def check(root,path,build):
    data=json.loads(path.read_text())
    expected=template(root,build)
    require(data['baseline']==expected['baseline'] and data['build']==build,'stale baseline or build')
    require(set(data['cases'])==set(expected['cases']),'case set mismatch')
    failures=[]
    for k,t in expected['cases'].items():
        try:
            row=data['cases'][k]
            require(set(row)==set(t) and all(row[x]==t[x] for x in ('mode','requirements')),'mapping changed')
            for part in ('automation','human'):
                if part not in t:
                    continue
                r=row[part]
                require(set(r)==set(t[part]),'incorrect fields')
                require(all(isinstance(v,str) and v.strip() for f,v in r.items() if f!='decisions'),part+' incomplete')
                f=(path.parent/r['file']).resolve()
                require(f.is_relative_to(path.parent.resolve()) and f.is_file() and f.stat().st_size>0,'invalid evidence')
                require(digest(f.read_bytes())==r['sha256'],'evidence digest mismatch')
                if part=='automation':
                    require(r['result']=='PASS','automation did not pass')
                    report=json.loads(f.read_text())
                    require(report['case']==k and report['build']==build and report['exit_code']==0 and
                            report['baseline']==expected['baseline'] and report['assertions'] and
                            all(a['result']=='PASS' and a['name'].strip() for a in report['assertions']) and
                            {a['requirement'] for a in report['assertions']}==set(t['requirements']),'invalid assertion report')
                else:
                    require(r['reviewer'].strip().casefold()!=r['reproducer'].strip().casefold(),'independent replay required')
                    stamp=datetime.datetime.strptime(r['utc'],'%Y-%m-%dT%H:%M:%SZ')
                    require(stamp<=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None),'future decision')
                    require(r['decisions']=={i:'ACCEPTED' for i in t['requirements']},'human acceptance missing')
        except (ValueError,KeyError,OSError,TypeError,AttributeError) as exc:
            failures.append(f'{k}: {exc}')
    require(not failures,'\n'.join(failures))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['lint','init','check'])
    parser.add_argument('path',type=pathlib.Path,nargs='?')
    parser.add_argument('--build',help='SHA-256 of immutable release and environment manifest')
    args=parser.parse_args()
    try:
        rows=matrix(ROOT)
        print(len(set(i for _,ids in rows.values() for i in ids)),'requirements,',len(rows),'scenarios')
        if args.action!='lint':
            require(args.path and re.fullmatch('[0-9a-f]{64}',args.build or ''),'provide path and --build SHA-256')
            if args.action=='init':
                with args.path.open('x') as f:
                    json.dump(template(ROOT,args.build),f,indent=2)
            else:
                check(ROOT,args.path,args.build)
                print('Evidence preflight only. Authenticate decisions and verify runner provenance separately.')
    except (ValueError,KeyError,OSError,TypeError,AttributeError) as e:
        sys.exit('BLOCKED: '+str(e))
