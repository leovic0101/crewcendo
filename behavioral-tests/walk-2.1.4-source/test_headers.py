from pathlib import Path
import hashlib,sys,tempfile,re
root=Path('/Volumes/dev/development/forgemind/specs/001-local-print')
assert not sys.flags.optimize
src=(root/'verify.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='798d0b73fda6864348ef877cf6c508b87396a1769e31053da3f06a0846c6e8b5'
ns={'__file__':str(root/'verify.py'),'__name__':'fixture'}
exec(compile(src,'verified source','exec'),ns)
with tempfile.TemporaryDirectory() as d:
    p=Path(d)
    (p/'spec.md').write_bytes((root/'spec.md').read_bytes())
    doc=(root/'VALIDATION.md').read_text()
    cases=ns['matrix'](root)
    assert len(cases)==31
    for key in cases:
        body=doc.split('### '+key+' · ',1)[1].split('\n',1)[1].split('### AT-',1)[0]
        for mode in ['AUTO','HYBRID','MANUAL','Unexpected']:
            (p/'VALIDATION.md').write_text(doc+'\n### '+key+' · '+mode+'\n'+body)
            try:ns['matrix'](p)
            except ValueError as e:assert str(e) in ('guide mismatch','unexpected or duplicate scenario heading')
            else:raise AssertionError((key,mode))
print('124 repeated headings rejected')
