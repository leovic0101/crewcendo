"""Create a disposable negative control. Never edit either enrolled page."""
from pathlib import Path
import runpy,sys
root=Path(sys.argv[1]).resolve()
m=runpy.run_path(str(root/'tests/test_m0_docs.py'))
text=(root/'docs/architecture.html').read_text()
bad=text.replace('</style>','.flow li { animation: trace 14s infinite } #pause:checked ~ .flow li { animation-play-state: running }\n</style>',1)
assert text!=bad
doc=m['check_markup'](bad)
m['check_register'](doc,{n:(root/n).read_text() for n in m['SOURCES']})
m['check_motion'](doc)
with Path('override.html').open('x') as f:f.write(bad)
print('Static validator accepts altered page')
hidden=text.replace('</style>','#evidence { display: none }\n</style>',1)
doc=m['check_markup'](hidden)
m['check_register'](doc,{n:(root/n).read_text() for n in m['SOURCES']})
m['check_motion'](doc)
with Path('hidden.html').open('x') as f:f.write(hidden)
print('Static validator accepts hidden register')
