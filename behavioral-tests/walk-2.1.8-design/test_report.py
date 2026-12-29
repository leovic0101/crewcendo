"""Static test for the optional interactive validation snapshot."""
from pathlib import Path
from html.parser import HTMLParser
import json
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.notes=[]
        self.disclosures=0
    def handle_starttag(self,tag,attrs):
        props=dict(attrs)
        assert tag not in ('form','iframe','object','embed','img','link')
        assert 'src' not in props and 'href' not in props
        if tag=='details': self.disclosures+=1
        if 'data-note' in props:self.notes.append(props['data-note'])
r=json.loads(Path('results.json').read_text())
path=Path(__file__).resolve().parent
report=path/'validation.html'
if not report.is_file():report=path.parents[1]/'docs/validation/VAL-0024_2026-12-28_walk-218-forgemind_v03.html'
html=report.read_text()
p=Page()
p.feed(html)
assert len(p.notes)==6 and all(p.notes) and p.disclosures>=17
assert r['work'] in html and r['evidence'] in html and r['status'] in html
assert html.count('<details>')==html.count('</details>')
assert html.count('<script>')==1 and "default-src 'none'" in html
print('PASS standalone brief, six excerpts, offline policy and matching work')

for risk in 'injection fabrication csrf host session script mesh endpoint export revision promotion dependency lan controller'.split():
    assert html.count(f'<code>/1/tests/{risk} · /2/controls/{risk}</code>')==1
assert 'INSPECTION ONLY' in html and 'Export blocked' in html
assert ('Do not approve this draft.' in html)==(r['status']=='Hold')
print('PASS all 14 risk references and decision scope')
