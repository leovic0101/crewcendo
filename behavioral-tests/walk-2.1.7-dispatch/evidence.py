from pathlib import Path
import json,sys,html
root=Path.home()/'Documents/Codex/Walk-Dispatch-2.1.7'
assert Path.cwd()==root/'bin'
sys.path.insert(0,str(root/'bin'))
import flow as f
g,c=f.g,f.c
with c.locked():m=f.model([str(g.FM),str(g.SC)])
assert m['eligible'] and not m['receipt']
page=f.render(m).decode()
assert page==(root/'reports/Compass.html').read_text()
trials=[]
for p in sorted((root/'records').glob('*.jsonl'),key=lambda p:p.stat().st_mtime):
    rows=list(map(g.decode,p.read_bytes().splitlines()))
    mode=rows[0]['mode'];calls=[x for x in rows if x['event']=='generation']
    if mode!='live':
        assert rows[-1]['event']=='stopped' and not (root/'packages'/p.stem).exists()
        assert [x['role'] for x in calls]==(['Compass'] if mode=='lost' else [])
    else:
        assert p.stem==m['key'] and len(calls)==9
        assert len({r['authorization']['nonce'] for r in calls})==9
    trials.append(dict(mode=mode,job=p.stem,sequence=[x['role'] for x in calls],stage=[x['authorization']['stage'] for x in calls],outcome=rows[-1].get('reason',m['state']),sha256=g.sha(p.read_bytes())))
assert [t['mode'] for t in trials]==['disabled','timeout','lost','live']
here=Path(__file__).resolve().parent
(here/'results.json').write_text(json.dumps(dict(build=m['build'],evidence=m['evidence'],trials=trials),indent=2))
block="""<section><small>VAL-0021 · MAC VALIDATION · 27 DECEMBER 2026</small><h2>Three stops, then one complete review</h2>
<p>Each failed test started zero specialists. With a working authorization hook the same installation completed a synthetic ForgeMind review in 58 seconds. <b>The operator has made no decision on this draft.</b></p>
<div class="path"><b>Local Chat</b><b>Check hook settings</b><b>Require fresh grant</b><b>Run one role</b><b>Recheck before next call</b></div>
<p>Walk Guard runs the shared role instructions with GPT-OSS 20B via local Ollama. It owns each dispatch. The retired native Copilot task route stays blocked. Other chats and previous adapters are outside this control.</p>
<table><thead><tr><th>Condition</th><th>Compass calls</th><th>Specialist calls</th><th>Outcome</th></tr></thead><tbody>"""
for t,name in zip(trials,['Disabled signal','Hook exceeded 1 second','Authorization lost after planning','Healthy']):
    count=t['sequence'].count('Compass')
    block+=f"<tr><td>{name}</td><td>{count}</td><td>{len(t['sequence'])-count}</td><td>{html.escape(t['outcome'])}</td></tr>"
block+='''</tbody></table><p>The disabled and lost states were injected in the installed controller. The actual VS Code setting remained on. The timeout killed a real stalled authorization process. A separate worker-stage test forced a timeout before Probe. The healthy run made nine separate calls, each with a distinct one-use grant.</p>
<aside>Review scope · Probe found the deliberately missing VER-01 link. Forge selected a restoration on a copy. Sentinel verified it. Scribe repeated Atlas. Their agreement supplies no additional independent evidence. VER-02 and AT-29 remain partial.</aside>
<details><summary>What the tests establish</summary><p>12 controller tests, 4 settings tests, 4 intake tests, 80 guard tests, 11 workflow tests and 57 ForgeMind checks passed. The settings tests used mocked configuration. The operational checks ran from the ForgeMind VS Code window. An earlier trial stopped on an incompatible process clock and was preserved separately. The corrected build uses a shared expiry time plus a local monotonic deadline.</p><p>One disposable decision persisted and a duplicate returned HTTP 403. A modified package failed integrity validation. SQLite integrity was good and the real ledger stayed empty. This page has no approval controls.</p></details>
<details><summary>Why native delegation remains suspended</summary><p>The prior native hook timeout allowed a worker to start. The <a href="https://docs.github.com/en/copilot/reference/hooks-reference">GitHub hook reference</a> documents this fallback. Walk Guard calls its own mandatory hook and checks VS Code’s hook setting. It cannot police unrelated agents or certify the health of every Copilot hook. Keep the native route retired. The controller trusts the Mac account, extension host, private installation and local inference service. A compromised host is outside this protection.</p></details>
<details><summary>Reproduce in VS Code</summary><p>Use ForgeMind.code-workspace. A new trial supersedes the current pending item. Before new work, run Walk Guard: Test disabled hooks and timeout. Check for three passes. Open a new Local chat, choose Ask, select @walkguard with Tab and submit the request in section 01 once. Open the guarded review and compare the ID. Stop on a hold or missing record. For a ready draft only, use Walk Guard: Final work decision (operator only) and keep the terminal code private.</p></details>
<details><summary>Work IDs and journal fingerprints</summary>'''
for t in trials:block+='<p>'+t['mode']+' · <code>'+t['job']+'</code><br><code>'+t['sha256']+'</code></p>'
block+='</details></section>'
css='''<style>.path{display:flex;flex-wrap:wrap;gap:7px}.path b{padding:10px;border-radius:7px;background:#d9f1e9}table{width:100%;font-size:clamp(12px,2vw,16px);border-collapse:collapse}th,td{text-align:left;border-bottom:1px solid #ccd;padding:.45em}summary{font-weight:700;cursor:pointer}details{padding:.6em 0}code{overflow-wrap:anywhere}@media(prefers-reduced-motion:no-preference){.path b{animation:enter .5s backwards}.path b:nth-child(2){animation-delay:.3s}.path b:nth-child(3){animation-delay:.6s}.path b:nth-child(4){animation-delay:.9s}.path b:nth-child(5){animation-delay:1.2s}@keyframes enter{from{opacity:0;transform:translateY(6px)}}}</style>'''
page=page.replace('</header>','</header>'+css+block)
assert not any(s in page for s in ['<script','<form','/Users/','/Volumes/'])
(here/'validation.html').write_text(page)
print(m['key'],m['evidence'])
