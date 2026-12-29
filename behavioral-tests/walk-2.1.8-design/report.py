import os,sys,json,hashlib,sqlite3
from pathlib import Path as P
from html import escape as e
here=P(__file__).resolve().parent
sys.path.insert(0,str(here))
import build
base=build.base
os.chdir(base/'bin');sys.path.insert(0,os.getcwd())
import flow as f
g=f.g
m=f.model([str(g.FM),str(g.SC)])
key=m['key']
a=m['answers']
logs=[g.decode(x) for x in (base/'records'/(key+'.jsonl')).read_bytes().splitlines()]
calls=logs[1:-1:2]
assert len(calls)==6 and logs[0]['model']=='copilot/gpt-6.1-terra'
manifest=dict(scope='Supervised inspection-only M0-02 design review',extension='2.1.815',releaseDecision='pending',runtimeFiles=json.loads((base/'bin/files.json').read_bytes()),version='2.1.8',build=base.name,status=m['state'],provider=m['provider'],work=key,time=m['time'],evidence=m['evidence'],runtime=logs[0]['release'],vsix=build.sha((base/'walk-design.vsix').read_bytes()),dispatch=[dict(time=r['time'],role=r['role'],stage=r['authorization']['stage'],input=r['authorization']['input']) for r in calls],history=m['history'],artifacts={k:build.sha(v.encode()) for k,v in m['docs'].items()})
(here/'results.json').write_text(json.dumps(manifest,indent=2)+'\n')
out=(base/'reports'/('WORK-'+key+'.html')).read_text()
assert out.encode()==f.render(m)
notes=[a[0]['reason'],a[1]['independentConcern'],a[2]['concern'],a[3]['openQuestions'],a[4]['finding'],a[5]['recommendation']]
route=''.join(f'<button data-note="{r["time"][11:19]} UTC · {e(notes[i])}">{i+1} · {r["role"]}</button>' for i,r in enumerate(calls))
if m['eligible']:
    decision="""<p><b>Review once.</b> Compare the design with the proposed risk controls. If the design is adequate to retain for discussion, accept the draft. If any critical issue is unresolved, defer or decline. This choice never authorizes implementation.</p>
    <ol><li>In ForgeMind use ⇧⌘P → Walk Design: Open current review. Match the work ID and evidence fingerprint.</li><li>Choose Walk Design: Final work decision (operator only). Use the private link and terminal code within 15 minutes. Accept retains the draft. Decline closes it. Defer records nothing.</li><li>Stop with Ctrl+C and reopen the review. Verify one matching receipt after Accept or Decline, none after Defer.</li></ol>"""
else:
    decision="""<p><b>Do not approve this draft.</b> The controller blocked the owner form. No release or implementation decision is available. Resolve the objections in a new version. Preserve this run for comparison.</p>"""
overview=f"""<section><h2>What happened</h2><p>{e(a[5]['summary'])}</p><p><b>Compass recommends</b> · {e(a[5]['recommendation'])}</p><p><b>Independent review</b> · {e(a[4]['finding'])}</p><p>Five roles · Six requests · 14 proposed tests · Eight error outcomes · Zero live decisions</p></section>"""
if not m['eligible']:
    out=out.replace("Accept retains this exact design package locally. Decline closes it. Defer leaves it pending.", "The controller has disabled all decision options on this run.")
for name,label in [('m0-interfaces.md','Read the proposed interfaces and errors'),('m0-adr-proposals.md','Inspect the design proposals'),('m0-threat-model.md','Inspect all 14 risks and proposed tests')]:
    out=out.replace('<section><h2>'+name+'</h2><pre>', '<section><details><summary>'+label+'</summary><pre>',1).replace('</pre></section>','</pre></details></section>',1)
overview+="""<section><h2>Inspection only · What changed</h2>
<p>The owner chose to keep export disabled. Even a valid selection cannot create an STL, transfer a file or send a printer command. M0 exit remains incomplete. Walk can retain a design locally.</p>
<table><tr><th>Build 810 concern</th><th>Build 815 proposal</th><th>Check on this Mac</th></tr>
<tr><td>35 citations would exceed 32</td><td>Up to four candidates with eight references each. One-use aliases replace durable IDs.</td><td>Count, missing and foreign references, scope, expiry and replay</td></tr>
<tr><td>A DEV label could be stripped</td><td>Separate trust for production origin, purpose and content. No promotion route.</td><td>Temporary keys and signed test data. Relabeled material rejected.</td></tr>
<tr><td>Old evidence after a restart</td><td>Serialize changes. Check an independent checkpoint and stop on mismatch.</td><td>Two operation orders and a restored SQLite snapshot compared with a simulated checkpoint.</td></tr></table><p>Build 812 also raised job permissions, unverified identity on denial and missing boundary detail. Sections P and Q now inventory assets, trace the data flow, limit access to the prebound job owner and distinguish an anonymous rejection from an authenticated action. Selection uses a separate local ID. Prior work df44f571e81943c6aa23b42ca0e51cff remains stopped.</p>
<p>These are contract exercises. Operational isolation, durable independent checkpoints and production trust remain unverified. Product implementation is blocked.</p></section>"""
overview+=f"""<section><h2>Decision boundary</h2><p>Build 815 · Local supervision only · {e(m['state'])}</p>
<p><b>Compass planning</b> · {e(a[0]['reason'])}</p><p><b>Probe</b> · {e(a[1]['independentConcern'])}</p><p><b>Bastion</b> · {e(a[2]['concern'])}</p><p><b>Atlas</b> · {e(a[3]['openQuestions'])}</p>
<p>Supplemental work after dispatch separates unchanged job data from the required audit update and checks every required cube reference field. ADR 006 also proposes limits on checkpoint scans, explicit reference facts for all eight report types and a future authenticated endpoint. Inference stays fake-only. These examples do not change the sealed verdict.</p>
<details><summary>Local verification and fingerprints</summary><p>50 Python unit tests and 62 ForgeMind development checks passed. Disposable tests checked single approval, invalid code, duplicate submission, stale evidence and deferral. No production evidence or live consent was generated.</p><p>Runtime · <code>{manifest['runtime']}</code></p><p>Extension archive · <code>{manifest['vsix']}</code></p><p>Review · <code>{manifest['evidence']}</code></p></details></section>"""
intro=overview+f"""<section><h2>One prompt in ForgeMind</h2><p>Copilot Chat · Local → Ask · GPT-6.1 Terra</p><pre>@walkdesign M0-02</pre>
<p>Compass wrote the assignments and reconciled the results. The independent controller enforced a fixed order and a separate, tool-free request for each step. Probe and Bastion each saw their own brief and the same contract. Neither saw the other’s response or Atlas’s design. Atlas received both. Sentinel reviewed the original contributions.</p>
<div id="route">{route}</div><p><button id="play">Replay handoffs</button></p><output aria-live="polite">Select a role for an excerpt of its recorded response. Playback is local.</output>
<p>Build 815 used six review calls and one additional Compass planning call in a separate authorization drill. Build 812 used six calls including its drill and stopped at Sentinel on invalid response.coverage. Build 814 used seven calls and held on citations, risk assignments and rollback. Build 815 adds a source artifact ID, a full state checkpoint and evidence references in section R and the risk register. In total 20 calls may consume subscription credits. All six requests in this review used the same model. Context isolation does not remove shared model bias. This workflow uses the pinned role profiles through Copilot’s model interface. Native subagent delegation remains suspended.</p></section>
<section><h2>What you are deciding</h2>{decision}<p>This is a standalone snapshot. No model requests or decisions are made here. The operator view is authoritative.</p></section>"""
intro+="""<section><h2>What if the evidence changes?</h2>
<p>Illustration of the proposed design. Neither path can export.</p>
<div id="steps" style="display:flex;gap:1rem;flex-wrap:wrap"><b>1 · Inspect</b><b>2 · Change units</b><b>3 · Restart</b><b>4 · Compare</b></div>
<button id="clean">Current journal</button><button id="crash">Restore old journal</button><p id="trace" aria-live="polite">Choose a scenario to replay.</p></section>"""
owners={row[0].strip():row[1].strip() for row in [line.split('|')[1:-1] for line in (here/'responsibilities.md' if (here/'responsibilities.md').is_file() else here.parents[1]/'specs/017-compass-design/responsibilities.md').read_text().splitlines() if line.startswith('|')][2:]}
assert set(f.RISKS)<=set(owners)
intro+='<section><h2>Who verifies each risk?</h2><p>Supplemental index. The roles below are proposed responsibilities. No person is assigned by this report. Each entry points to the recorded Probe test and Bastion control by risk key. All product evidence is pending.</p>'
trace=['# M0-02 · SEC-01 evidence index','',f'Work `{key}` · `{m["evidence"]}`','', 'Supplemental index outside the sealed run. Each reference identifies a JSON pointer in review.json. Each future evidence record needs the reviewer, input digest, revision, clean control, attack case, expected and observed result, redacted denial and empty device spy. Never infer acceptance from a proposed test.','']
for risk,title in f.RISKS.items():
    ref='M002-'+risk.upper()
    test=a[1]['tests'][risk]
    control=a[2]['controls'][risk]['control']
    intro+=f'<details><summary>{e(ref)} · {e(title)}</summary><p>{e(owners[risk])} · Proposed</p><p><b>Control</b> · {e(control)}</p><p><b>Negative test</b> · {e(test)}</p><code>/1/tests/{risk} · /2/controls/{risk}</code></details>'
    trace.extend([f'## {ref} · {title}', '', f'{owners[risk]} · proposed · no human assignment · pending', '',f'Probe `/1/tests/{risk}` · Bastion `/2/controls/{risk}`',''])
intro+='</section>'
(here/'evidence-index.md').write_text('\n'.join(trace))

proof="""<section><h2>How to judge this review</h2>
<p>Inspection keeps development on the existing Mac. It limits file exposure and defers export qualification costs. The tradeoff is that the STL export milestone remains open. Lifting this boundary requires a separate reviewed design. Deferring retains the evidence at no further model cost.</p>
<p>Disabled and timed-out authorization allowed no calls. Revocation after planning allowed no specialists. The chat gate rejected export, handoff, printing and approval inputs. Offline tests used disposable data. The decision ledger was checked separately. SEC-01 and AT-23 remain partial.</p>
<p>For independent verification, compare the work ID and digest below with Walk Design → Open current review. Read the original answers and check each risk against its proposed test. The prior hold remains archived under work 8c0b1883c34c4c7fb07f5dbdd00217b5.</p></section>"""
script="""<script>const roles=[...document.querySelectorAll('[data-note]')];let timer;function show(i){roles.forEach((x,j)=>x.classList.toggle('active',i===j));document.querySelector('output').textContent=roles[i].dataset.note}roles.forEach((x,i)=>x.onclick=()=>{clearInterval(timer);show(i)});document.querySelector('#play').onclick=()=>{clearInterval(timer);let i=0;show(i);timer=setInterval(()=>{show(++i);if(i===roles.length-1)clearInterval(timer)},2600)};let clock;
function replay(revoked){
 clearInterval(clock);
 const steps=[...document.querySelectorAll('#steps b')];
 const msg=['A synthetic inspection records revision 1.','Changing units creates revision 2 and invalidates existing references.','Restart clears the previous session.',revoked?'Restored revision 1 disagrees with checkpoint 2. Freeze inspection. Export blocked.':'Revision 2 matches. Reauthenticate and inspect again. Export blocked.'];
 let i=0;
 function step(){steps.forEach((x,j)=>x.style.background=j===i?'#ffcf6f':'transparent');document.getElementById('trace').textContent=msg[i++];if(i===4)clearInterval(clock)}
 step();clock=setInterval(step,1800)
}
document.getElementById('crash').onclick=()=>replay(true);
document.getElementById('clean').onclick=()=>replay(false);
</script>"""
out=out.replace('<title>',"""<meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';script-src 'unsafe-inline';base-uri 'none';form-action 'none'"><title>""").replace('</style>','th,td{padding:8px;border-bottom:1px solid #cad8d2;text-align:left;vertical-align:top}table{width:100%;font-size:15px;border-collapse:collapse}button{margin:3px}button.active,button:hover{background:#ffcf6f;color:#102e40}output{display:block;padding:14px;background:#e5f5f0}summary{color:#15504f}</style>').replace('</header>','</header>'+intro,1).replace('</html>',proof+script+'</html>')
assert '<form' not in out and out.count('data-note=')==6
(here/'validation.html').write_text(out)
print(key,m['state'],len(out))
