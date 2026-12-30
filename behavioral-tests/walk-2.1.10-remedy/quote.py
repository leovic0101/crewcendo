import sys,runpy
from pathlib import Path
t=runpy.run_path(str(Path(sys.argv[1])/'tests/test_m0_docs.py'))
for field,before,after in [('quote','Exact text</q>','Exact text<em> fabricated</em></q>'),('source','sample.md</code>','sample.md<em> made up</em></code>'),('label','VERIFIED</strong>','VERIFIED<em> unknown</em></strong>'),('link','INFERRED E3</a>','INFERRED E3<em> E7</em></a>')]:
    doc=t['CONTROL'].replace(before,after,1)
    assert doc!=t['CONTROL']
    try:t['check_register'](t['check_markup'](doc),t['FIXTURES'])
    except ValueError:print('Rejected',field)
    else:print('Accepted',field)
