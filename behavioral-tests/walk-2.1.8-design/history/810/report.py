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
manifest=dict(version='2.1.8',build=base.name,status=m['state'],provider=m['provider'],work=key,time=m['time'],evidence=m['evidence'],runtime=logs[0]['release'],vsix=build.sha((base/'walk-design.vsix').read_bytes()),dispatch=[dict(time=r['time'],role=r['role'],stage=r['authorization']['stage'],input=r['authorization']['input']) for r in calls],history=m['history'],artifacts={k:build.sha(v.encode()) for k,v in m['docs'].items()})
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
overview+="""<section><h2>Why the draft is on hold</h2>
<p>With separate reports for each candidate, five candidates need at least 35 references. The contract permits 32. How should the model cite a report without receiving a protected key?</p>
<p><b>Proposed correction outside the reviewed draft</b> · Limit each proposal to four candidates with eight temporary references each. Resolve those references locally. Two supplemental checks reproduced the count problem and tested a smaller batch with missing, duplicate, unknown and foreign references.</p>
<p>Keep synthetic evidence out of acceptance even if someone removes a DEV label. Require trusted origin. Test units changes on both sides of publication and restart from a stale journal after withdrawal. These product tests are pending. No owner action can lift this hold on the sealed run.</p></section>"""
intro=overview+f"""<section><h2>One prompt in ForgeMind</h2><p>Copilot Chat · Local → Ask · GPT-6.1 Terra</p><pre>@walkdesign M0-02</pre>
<p>Compass wrote the assignments and reconciled the results. The independent controller enforced a fixed order and a separate, tool-free request for each step. Probe and Bastion each saw their own brief and the same contract. Neither saw the other’s response or Atlas’s design. Atlas received both. Sentinel reviewed the original contributions.</p>
<div id="route">{route}</div><p><button id="play">Replay handoffs</button></p><output aria-live="polite">Select a role for an excerpt of its recorded response. Playback is local.</output>
<p>Build 810 used six role requests for this work item. Its separate revocation check used one planning call. Builds 805–808 each used seven calls including the revocation drill. Build 809 stopped after its drill and five review responses. Across these six builds, 41 model requests may consume subscription credits. No billing amount was verified. All six requests in this review used the same model. Context isolation does not remove shared model bias. This workflow uses the pinned role profiles through Copilot’s model interface. Native subagent delegation remains suspended.</p></section>
<section><h2>What you are deciding</h2>{decision}<p>This is a standalone snapshot. No model requests or decisions are made here. The operator view is authoritative.</p></section>"""
intro+="""<section><h2>What changed since the hold?</h2>
<p>Previous work <code>9fac295678bb4d81ae4ff1345bbe6e30</code> remains held. The following experiments used temporary data on the development Mac. Their scope is narrower than the proposed product controls.</p>
<h3>1 · Can a recovered file still be used?</h3>
<p>Proposal H permanently invalidates a withdrawn pair. A restart also expires the old permission. In a temporary SQLite database a child exited just before commit and just after it. The journal and eligibility flag changed together or stayed unchanged. Both recovered cases rejected the old authorization in the new epoch.</p>
<div id="steps"><b>1 · Publish the pair</b> → <b>2 · Revoke permission</b> → <b>3 · Restart</b> → <b>4 · Verify files</b></div>
<p><button id="crash">Replay revocation and restart</button> <button id="clean">Compare a clean restart</button></p>
<p id="trace" aria-live="polite">Illustration only. Select either scenario to follow a synthetic file.</p>
<h3>2 · What if someone copies a cookie?</h3>
<p>Proposal I binds the session to a signing key. A second temporary key with the correct cookie failed verification. Two concurrent uses of one valid proof succeeded exactly once. Expired, altered and replayed requests failed. This exercise used Node Web Crypto. Browser login, peer verification and malicious same-origin scripts require separate tests.</p>
<h3>3 · Can a worker read unrelated data?</h3>
<p>Proposal J denies access unless confinement is verified. The unrestricted control could read both dummy files, write, alter a synthetic audit record, reach a dummy service socket and connect to the test listener. The restricted Mac child could do none of those things. Both correctly returned 8 for the span of 1, 4 and 9. A 65-byte fixture exceeded the example’s 64-byte limit. This small experiment cannot establish the full geometry limits, identity separation or power-loss behavior.</p>
<details><summary>Repeat the local experiments</summary><p>In the reviewed test directory use the operator guide to run test_recovery.py, test_session.cjs and test_worker.py. Require both restart tests, the session assertions and the paired Mac control to pass. A missing Mac restriction is a failed check. No model calls or approval required.</p></details></section>"""
intro+="""<section><h2>Which files could be handed off?</h2>
<p><b>None today.</b> The proposed demonstration would recognize only pre-reviewed synthetic fixtures with an independently signed reference. The Mac test used temporary keys. No real reference inventory was provisioned.</p>
<p>Two workers could produce the same wrong answer. In proposal M the local authority also checks the approved source, exact transform, measurements and output digest. Unknown input stays available for inspection only. A copied file cannot be recalled. Proposal N denies stale or offline handoff, even if both workers agree.</p>
<p><b>Cost and tradeoff</b> · A small reference collection limits the initial review effort and keeps the trust assumptions visible. It restricts which examples can be exported. Broader coverage requires an independently reviewed geometry verifier. Physical tolerances remain an owner decision under D08. The cube criterion applies only to a synthetic test.</p></section>"""
rows=[line.split('|')[1:-1] for line in (here/'responsibilities.md' if (here/'responsibilities.md').is_file() else here.parents[1]/'specs/017-compass-design/responsibilities.md').read_text().splitlines() if line.startswith('|')][2:]
assert len(rows)==15
table=''.join('<tr>'+''.join('<td>'+e(cell.strip())+'</td>' for cell in row)+'</tr>' for row in rows)
intro+=f"""<section><h2>Owner decision · What should the demonstration allow?</h2>
<p><b>Follow-up outside the sealed review.</b> The original proposal requires two independent custodians before any reference can authorize export. A single person operating two keys cannot demonstrate that separation. No keys, limits or people have been configured.</p>
<h3>Option A · Keep inspection available and leave export blocked</h3>
<p>Recommended while only one operator is available. Keep synthetic geometry work and the manual handoff design in scope. This has the lowest operating cost. The export milestone cannot be marked complete until the missing controls are independently verified.</p>
<h3>Option B · Prepare for a controlled synthetic handoff</h3>
<p>Identify the fixture signer and a different release custodian. Review a small reference set and its rollback procedure. Require the verified build to reject a correctly signed substitution and a revoked key. This preserves the M0 export objective with added setup and recurring review. Copies outside ForgeMind remain beyond recall.</p>
<p>The choice changes the proposed operating model only. This choice cannot record a work decision. Physical tolerances under D08 remain out of scope for synthetic arithmetic.</p>
<details><summary>Proposed human owners and evidence for 15 risks</summary>
<p>The human roles are proposals. Agents support them without decision authority. The request included proposed human roles. The supporting agent crosswalk is supplemental. No human was assigned.</p>
<div style="overflow:auto"><table><thead><tr><th>Risk</th><th>Human role</th><th>Agent support</th><th>Evidence</th></tr></thead><tbody>{table}</tbody></table></div></details></section>"""
proof="""<section><h2>Options and residual risk</h2>
<p><b>Preferred approach</b> · Reuse the SQLite journal and operating-system controls. A separate local authority process avoids a remote database but adds startup and access checks. The costs are a serialized writer, extra session checks and a platform-specific worker launcher. Keep publishing blocked until actual access, storage and isolation checks pass. Missing proof warrants deferral.</p>
<p><b>Fallback</b> · Keep the workflow at inspection only. This costs less to maintain but delays manual export. A recorded completion alone can never authorize a handoff. Neither option grants printer authority.</p>
<p>Before enabling export, independently test effective access to the configured destination, concurrent writers, a lost process, revocation and a crash on either side of publication. If any guarantee is missing, keep export blocked. A different destination needs an explicit change to M0-D4. No location was changed in this run.</p></section>
<section><h2>Verification record</h2>
<p>Disabled authorization and timeout stopped before Compass. Revocation stopped after one planning request. Zero specialists ran in the three drills. Disabled and lost signals were simulated, and the permission process actually timed out. No global settings changed.</p>
<p>The 36 Python tests include a withdrawal and copy check, two reference and vertex checks, two supplemental publication and display checks, two arithmetic checks, three dependency and evidence checks, three ordering checks, two lock and record checks, two illustrative handoff cases, two process exits, a Mac worker experiment and 16 controller tests. The three design ordering tests reproduce the stale revision risk and check proposed serialization and restart behavior in an abstract model. The 16 controller tests and mock transport checks cover profile matching, role order, one-use grants, denial, prompt scope, output validation and the shared design baseline. A disposable end-to-end rehearsal rejected changed files and preserved pending work. A separate local form test rejected stale evidence, wrong codes, duplicate decisions and replay. The release and candidate ledgers were checked read-only. No approval was recorded. All 62 ForgeMind development tests passed. The 14 proposed security scenarios below are still unexecuted.</p>
<details><summary>What changed before this run?</summary><p>Build 800 stopped on invalid Bastion output. The specific field was not retained. Build 801 stopped on Sentinel’s architecture field. Probe raised replay and uncertain outcomes, Bastion flagged export safety, and Atlas requested explicit decisions. Codex drafted proposals A through D and separated the implementation hold from review of this draft. Build 802 completed all six requests but held the design because revision and permission changes could race export publication. Its form was blocked. Build 803 adds a serialized publication point, reconciliation authority, bounded records and audit assertions. Build 803 also held. Probe and Bastion questioned writer isolation. Sentinel questioned candidate mapping and disclosure. Build 804 adds proposal G, an explicit mapping rule and optional rationale. Two additional disposable tests check contention between cooperating processes, recovery after lock release and optional text. They do not establish production permissions, power loss tolerance or real export safety. Build 804 held on withdrawal, identity and isolation. The revised package addresses those points in H, I and J and separates denial logging from device calls. Build 805 kept the hold because a dependency might inherit trusted access. Build 806 separates the orchestrator from the trusted writer in K and unifies export(candidateId). Build 806 held on trusted measurements. Proposal L now specifies independent comparison, exact rotations and synthetic cube checks. Physical tolerances remain an owner decision. Build 807 held because agreeing parsers could both be wrong and a withdrawn copy could outlive its permission. Build 808 adds per-risk ownership, exact vertex identity, an independent reference requirement and explicit manual limits. Build 808 held on withdrawal scope and signer compromise. Build 809 binds references to an independent release pin and limits withdrawal guarantees to ForgeMind. Build 809 stopped before reconciliation when its last input reached 50,723 bytes. Build 810 condensed the contract, clarified human responsibilities and specified the handoff procedure. Replaying inputs from builds 805–809 offline verified that they fit within the same 50,000 byte limit. Prior reviews remain intact.</p></details>
<details><summary>How to reproduce</summary><p>Use the ForgeMind workspace on the trusted development Mac. Verify the build and run the offline tests in the operator guide. With no pending review, send @walkdesign checks in Local Ask with a named Copilot model and no attachments. Require three passes. Send @walkdesign M0-02 once, then match the route, evidence and findings. Do not rerun a hold. Live calls may consume credits. Reviewing the existing report costs no model calls.</p></details>
<p>Evidence sources include ForgeMind tasks.md M0-02, spec.md SEC-01 and partial AT-23, ADR 0002 and the protected local journal under records/WORKID.jsonl. Walk 2.1.7 is preserved separately. Keep the owner account, extension host and private storage trusted.</p></section>""".replace('WORKID',key)
script="""<script>const roles=[...document.querySelectorAll('[data-note]')];let timer;function show(i){roles.forEach((x,j)=>x.classList.toggle('active',i===j));document.querySelector('output').textContent=roles[i].dataset.note}roles.forEach((x,i)=>x.onclick=()=>{clearInterval(timer);show(i)});document.querySelector('#play').onclick=()=>{clearInterval(timer);let i=0;show(i);timer=setInterval(()=>{show(++i);if(i===roles.length-1)clearInterval(timer)},2600)};let clock;
function replay(revoked){
 clearInterval(clock);
 const steps=[...document.querySelectorAll('#steps b')];
 steps[1].textContent=revoked?'2 · Revoke permission':'2 · No revocation';
 const msg=['A file pair exists. No transfer occurred.',revoked?'The journal records withdrawal. Prior permission is invalid.':'No withdrawal is recorded. The next session still needs current authority.','Session state is gone. Handoff defaults to blocked.',revoked?'Files match. Historical completion is recorded. The withdrawal still blocks use.':'Files match. Historical completion alone is insufficient. Only fresh valid authority can enable use of a new export. The old epoch stays invalid.'];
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
