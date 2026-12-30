"""Compile a bounded Forge proposal to an inert review tree. No executable model text."""
import json,re,subprocess,sys,difflib
from pathlib import Path
FILES=['tests/test_m0_docs.py','docs/architecture.html','docs/overview.html']
ACTIONS={
 'sample':'Inspect the isolated worker trial record for an oversized synthetic input. Check peak memory and termination time.',
 'limits':'Compare the recorded peak memory and termination time of the oversized synthetic worker trial with the M0-S2 limits.'}
RESULTS={
 'bounds':'Peak memory stays within 2 GiB and termination takes at most 60 seconds. Missing proof or an unenforceable limit keeps M0-S2 blocked.',
 'gate':'The trial records a peak of at most 2 GiB and termination within 60 seconds. Otherwise keep M0-S2 blocked, including when either measurement is absent.'}
LABELS={'plain':'{} ', 'bracket':'[{}] ', 'dash':'{} — '}
FIXTURE=('Action: Replay fixture','Expected: The sample report shows one fixture result.')
def options():
    return dict(action=ACTIONS,expected=RESULTS,label=LABELS)
def red(source):
    return source.replace('class TestM0Docs(unittest.TestCase):\n','class TestM0Docs(unittest.TestCase):\n'+Path(__file__).with_name('regress.txt').read_text())
def compile_patch(source,proposal):
    if set(proposal)!=set(options()) or not all(isinstance(v,str) and v in options()[k] for k,v in proposal.items()):
        raise ValueError('invalid patch selection')
    label=LABELS[proposal['label']]
    actual=('Action: '+ACTIONS[proposal['action']], 'Expected: '+RESULTS[proposal['expected']])
    def mark(text):
        return re.sub(r'<li id="(E[0-9]+)">',lambda m:m[0]+label.format(m[1]),text)
    def spans(pair):return ''.join('<span>'+s+'</span>' for s in pair)
    t=red(source[FILES[0]])
    steps="# Only reviewed action and observation pairs. New assumptions require review.\nVERIFICATION_STEPS = {\n"
    for key,pair in [('E4',FIXTURE),('E15',actual)]:
        steps+='    "'+key+'": (\n'+''.join('        '+repr(s)+',\n' for s in pair)+'    ),\n'
    steps+='}\n\n\n'
    t=t.replace('def check_register',steps+'def check_register',1)
    t=t.replace('    ids = set()', '    require((root[0].findtext("title") or "").strip(), "missing page title")\n    ids = set()', 1)
    t=t.replace('        kind = row.findtext',f'''        require(row.text == {label!r}.format(key), "missing or mismatched evidence ID")
        kind = row.findtext''',1)
    t=t.replace('''            require(fields == ["strong", "span"] and row.findtext("span").strip(),
                    "missing verification step")''','''            require(fields == ["strong", "span", "span"], "action and observation required")
            require(key == ("E4" if sources is FIXTURES else "E15"), "unexpected assumption")
            require(tuple(el.text for el in row[1:]) == VERIFICATION_STEPS.get(key),
                    "unreviewed verification step")''')
    t=t.replace('    ids = set()', '    require((root[0].findtext("title") or "").strip(), "missing page title")\n    ids = set()', 1)
    t=t.replace('        kind = row.findtext("strong")','''        # Nested content could change rendered evidence after the checked prefix.
        require(all(not len(field) and not (field.tail or "").strip() for field in row),
                "unexpected content in evidence row")
        kind = row.findtext("strong")''')
    t=t.replace('        require(link.text == rows','''        require(not len(link), "unexpected citation content")
        require(link.text == rows''')
    t=mark(t.replace('<span>Replay fixture</span>',spans(FIXTURE)))
    t=t.replace('("Replay fixture", " ")','''("Replay fixture", " "), ("Action: Replay fixture", "banana"),
            ("Expected: The sample report shows one fixture result.", "Expected: banana"),
            ("<span>Expected: The sample report shows one fixture result.</span>", ""),
            ("Action: Replay fixture", "Action: <em>Replay fixture</em>")''')
    result={FILES[0]:t}
    for name in FILES[1:]:
        body=mark(source[name]).replace('#evidence { padding-left: 1.8rem }','#evidence { padding-left: 0; list-style: none }\n    #evidence li > span ~ span { display: block; margin-top: .35em }')
        body=re.sub(r'(<strong>ASSUMED</strong>)<span>[^<]+</span>',lambda m:m[1]+spans(actual),body)
        result[name]=body
    return result
def stage(folder,source,proposal):
    result=compile_patch(source,proposal)
    folder.mkdir(mode=0o700)
    changes=[]
    for name,text in result.items():
        dst=folder/name
        dst.parent.mkdir(exist_ok=True)
        dst.write_text(text)
        changes.extend(difflib.unified_diff(source[name].splitlines(True),text.splitlines(True),'a/'+name,'b/'+name,n=1))
    return ''.join(changes)
