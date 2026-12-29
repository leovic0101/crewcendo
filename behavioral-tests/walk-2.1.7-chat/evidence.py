from pathlib import Path
import sys,html,json,hashlib
here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()))
import flow as f
g,c=f.g,f.c
with c.locked():
    m=f.model([str(g.FM),str(g.SC)])
assert m['eligible']
key=m['key']
rows=[g.decode(x) for x in (g.STORE/(key+'.jsonl')).read_bytes().splitlines()]
assert rows[0]['channel']=='vscode-local-chat' and len([x for x in rows if x['event']=='intake'])==1
calls=[x for x in rows if x['event']=='generation']
assert all(not x['tools'] for x in calls)
doc=m['info']['doc']
assert doc['task']=='M0-03'
assert f.render(m)==(c.REPORTS/'Compass.html').read_bytes()
headers='<section><small>WALK 2.1.7 / MAC VALIDATION / 27 DECEMBER 2026</small><h2>One prompt reached human review</h2><p>One intake, '+str(len(calls))+' local model requests, zero intermediate prompts and zero real decisions. This read-only snapshot describes the tested draft. It does not confer authority.</p><div class="route">'
for n,x in enumerate(calls):
    headers+='<span style="animation-delay:'+str(n*.21)+'s">'+html.escape(x['role'])+' · '+html.escape(x['time'][11:19])+'</span>'
headers+='</div><p>UTC · Local Ollama GPT-OSS 20B · VS Code Chat · Local → Ask → @compass · 83 seconds</p><details><summary>How the work passed between roles</summary><ol>'
for x in doc['result']['plan']['steps']:
    headers+='<li><b>'+html.escape(x['role'])+'</b> · '+html.escape(x['reason'])+'</li>'
headers+='''</ol><p>Compass selected the planning team and compared their findings. The controller handled the fixed review sequence. Probe saw no previous specialist output. Forge selected one missing ID from the permitted set. The controller applied the correction on a copy and tested exact equality. Sentinel reviewed the mapping and the source replay in separate local requests.</p></details>
<p><b>Decision scope · Keep this as a partial draft?</b> The omission was intentionally introduced on a copy. The existing verifier caught all 31 scenario mismatches. Neither result proves product readiness. VER-02 and AT-29 remain partial. Scribe repeated Atlas verbatim. If you require three distinct explanations, defer or decline and request a separate review.</p>
<details><summary>What VS Code actually ran</summary><p>Local → Ask with default permissions. The first extension build stopped before inference when context was present. Build 2.1.701 discards implicit context, rejects inline references and passes only the typed goal. The completed reply displayed Ready for review. Open Compass review opened the matching WORK file. The participant uses separate Ollama requests with the real shared role instructions and ForgeMind guides. GPT-6.1 Terra appeared in the picker but did not power those requests. Native Copilot subagent execution remains untested in this run.</p><p>For another trial open ForgeMind.code-workspace, select Local and Ask, choose @compass and enter the goal shown below. Compare the new ID and evidence. Keep the code private. Only the operator command can initiate the final decision through this integration.</p></details>
<details><summary>Risk and recommendation</summary><p>Keep the local adapter for bounded reviews. It reuses installed inference and prevents model tool calls. It depends on a deprecated VS Code interface, so keep the 2.1.6 terminal workflow available. Revalidate permissions, isolation and replay denial before switching to native delegation. Local inference alone does not isolate VS Code from the network.</p></details>
<details><summary>Decision and integrity checks</summary><p>4 extension tests, 4 intake tests, 80 safeguard tests, 11 workflow tests and 57 ForgeMind development tests passed. A separate rehearsal used a disposable database to exercise the same evidence, check the displayed form, persist a test decision and deny a second submission. The live operator database remained unchanged.</p><p>Build · <code>'''+m['build']+'</code></p></details></section>'
body=f.render(m).decode().replace('</header>','</header>'+headers).replace('</style>','''.route{display:flex;flex-wrap:wrap;gap:8px}.route span{padding:6px 10px;background:#d9f2e9;border-radius:7px;font-size:14px}@media(prefers-reduced-motion:no-preference){.route span{animation:appear .45s backwards}@keyframes appear{from{opacity:.1;transform:translateY(5px)}}}</style>''')
assert all(x not in body for x in ['<script','<form','/Volumes/','/Users/'])
(here/'validation.html').write_text(body)
print('Validated report',key,m['evidence'])
