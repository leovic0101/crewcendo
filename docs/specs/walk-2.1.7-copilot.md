# Walk 2.1.7 · Copilot 2.1.728 · 28 December 2026

[Current release · Walk 2.1.8](walk-2.1.8.md) · This guide covers the separate Walk Team 2.1.7 workflow. ForgeMind M0-02 remains held and inspection-only.


**Accepted and released locally** · [First session](../GDE-0003_2026-12-28_walk-2.1.7-forgemind-start_v01.html) · [User manual](../MAN-0004_2026-12-28_walk-2.1.7-user-manual_v01.html) · [DEC-0011](../decisions/DEC-0011_2026-12-28_walk-217-release_v01.html) · [Validation and review](../validation/VAL-0023_2026-12-28_walk-217-remediation_v01.html) · [Test map](../../specs/016-verifier-remediation/tasks.md)

## First development prompt

Verify SUP-01 separation. Open ForgeMind.code-workspace and run ForgeMind Verify. In a new Local chat select Compass. Picker handoffs are manual.

```text
Start ForgeMind M0-02 (SEC-01, partial AT-23). Plan only. Use the forgemind root. Read AGENTS.md, the constitution, your Compass role guide, specs/001-local-print/{spec.md, plan.md, tasks.md}, ADRs 0001 and 0002, and docs/agents/Team.md. Cite the files and sections you used.

Check the M0-01 progress note and existing M0-03 scope and tests. Identify missing evidence without assuming isolation or acceptance. Prepare a small Atlas handoff for the threat model and interface contracts, an independent Bastion review brief and the first negative test. Explain what must be true before M0-05 can start. Use synthetic data only. No edits, commands, delegation, credentials, devices or approvals. Stop after the plan.
```

## Existing supervised M0-03 review

Release acceptance creates no draft decision. The following steps concern the fixed exercise only.

Open /Volumes/dev/development/forgemind/ForgeMind.code-workspace. Press ⇧⌘P and choose **Walk Team: Open current review**. Match work ID a192c65ad6464585abc7c893fb318f2c. Read the trace, source verdict and recommendations. Do this before new checks.

<p>Review the draft now while the evidence is current. The disposable test verified tamper detection, one saved decision and rejection of a repeated submission. Your live record is untouched.</p>
<ol><li>In ForgeMind press ⇧⌘P and select <b>Walk Team: Open current review</b>. Compare the ID above, the missing link, the restoration and Sentinel’s advice.</li><li>If the ID matches and the review is eligible, choose <b>Walk Team: Final work decision (operator only)</b>. Use the private local link and code in the terminal within 15 minutes.</li><li>Accept only to retain this draft. Decline closes the item. Defer if uncertain. Stop the session with Ctrl+C and reopen the review. Expect a single receipt after Accept or Decline and none after Defer. This does not release software or authorize printing.</li></ol>


## Repeat only when a new run is needed

Each run, including checks, supersedes the latest eligible item in this installation. Use the existing evidence first. Copilot requests can consume subscription usage. Only Terra was validated. No billing tier, remaining credits or per-call cost was verified.

1. In VS Code Copilot Chat choose Local → Ask → a named GitHub Copilot model. The validated selection was GPT-6.1 Terra. Leave permissions at Default. Remove attachments. Choose the registered @walkteam participant with Tab.
2. For a new installation or a changed policy, send `@walkteam checks`. Expect three PASS messages for simulated disabled hooks, real permit timeout, and simulated loss after one live Compass plan. Expect no specialists. If any control fails, stop. The one-time language model access prompt applies to this extension.
3. Send `@walkteam M0-03` once. This short command expands to the synthetic missing VER-01 review shown in the validation report. The controller can send eight or nine role requests to the selected Copilot model. There is no automatic fallback or retry. Each live handoff has independent authorization. A model error can stop work.
4. Choose **Open Copilot team review**. Compare the work ID with the response, inputs, role sequence, before and candidate files, and independent observations. Stop on a hold or unexpected result. Never repeat a run to get a different review verdict.
5. Only for an eligible item, use **Walk Team: Final work decision (operator only)**. Check the evidence and ID. Keep the code and local link private. Accept retains the draft, Decline closes it, Defer leaves it pending. Stop the session with Ctrl+C. Reopen the review to verify a single receipt. Neither action releases software or permits physical operations.

## Boundaries

This connected development participant sends the fixed synthetic task, shared role instructions, project guidance, scoped results, reviewed verifier code and test excerpts to GitHub Copilot. It does not read chat history or editor references into model requests. It cannot make arbitrary feature changes. Each agent uses a separate model request without tools. Native runSubagent delegation stays suspended. The independent permit and settings checks cannot attest every native hook. Keep the Mac account, VS Code installation and extensions trusted. Offline GPT-OSS service and prior Walk Guard records remain separate.


## Maintenance

Preserve ~/Documents/Codex/Walk-Copilot-2.1.7-728 and all earlier installations, including Walk-Dispatch-2.1.7 and Walk-Local-2.1.6. The older pinned launchers may refuse the updated verifier. The accepted local workflow has separate m6 tasks with fresh history and offline verification only.

From behavioral-tests/walk-2.1.7-remediation run /usr/bin/python3 -IB build.py verify and append local for the maintenance build. Run replay.py, supplemental.py, test_chat.py and test_dispatch.py with the same interpreter and flags. Run node test_model.cjs. From the installed bin directory run /usr/bin/python3 -IB test_guard.py then /usr/bin/python3 -IB flow.py test /Volumes/dev/development/forgemind /Volumes/dev/development/shared-copilot. Only while an eligible item is undecided, ../tools/audit.py with the same interpreter tests a disposable ledger. Keep live decisions private. Do not run tests with Python optimization.

Across builds each hold triggered a correction and an expanded regression test. Codex wrote the source changes. Forge reviewed the implementation and chose a bounded restoration in a synthetic trace. All product requirements remain pending independent acceptance.
