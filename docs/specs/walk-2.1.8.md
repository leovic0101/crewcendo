# Walk 2.1.8 · Compass for ForgeMind M0-02

**Walk 2.1.8 · Released 28 December 2026 · Build 2.1.815**  
Supervised local orchestration only. The owner approved the release once. Run remains paused.

[User manual and interactive handoffs](../MAN-0005_2026-12-28_walk-2.1.8-user-manual_v01.html) · [DEC-0012 · Approved scope](../decisions/DEC-0012_2026-12-28_walk-218-orchestration_v02.html) · [Release manifest](../validation/Walk-2.1.8-release.json)

[Agent prompt guide · 10 roles and 25 prompts](../GDE-0004_2026-12-28_shared-agent-prompts_v01.html) · [Editable prompts](../specs/agent-prompts.md)

**ForgeMind M0-02 · Hold · Inspection only** · Work `dd501e994b3d4977a6e764498e214c14`. No work decision recorded. In ForgeMind.code-workspace choose **Walk Design: Open current review**. [Replay the review](../validation/VAL-0024_2026-12-28_walk-218-forgemind_v03.html)

## Start with the current review

The [orchestration criteria](../../specs/017-compass-design/acceptance.md) apply to the workflow. The release decision has no effect on the ForgeMind design. The owner approved supervised local orchestration once in the project conversation. No additional release sign-off is needed. The historical candidate manifest and validation report retain their original status. The current work item is locked. A repeated prompt preserves that item and cannot create a fresh review. Keep inspection only. Export, implementation and printer operations remain outside scope.

In ForgeMind.code-workspace press ⇧⌘P and choose **Walk Design: Open current review**. Match the work ID in the [validation brief](../validation/VAL-0024_2026-12-28_walk-218-forgemind_v03.html). A static report cannot record consent.

1. Read Compass’s recommendation and Sentinel’s three improvements. Compare the original Probe test, Bastion control and Atlas contract for a units change. Unknown units must block, a change must invalidate dependent work and the recording fake must receive no device calls.
2. Review all 14 proposed negative tests and eight MCP-04 errors. These are design proposals. No product test is considered executed by this review. Treat unresolved critical findings as blockers. If Hold or Stopped appears, preserve the run and investigate. The operator form is unavailable.
3. For Ready for review only, use **Walk Design: Final work decision (operator only)**. Match the ID and evidence on the private local form. Use your own terminal code within 15 minutes. Accept retains the exact draft locally. Decline closes the item. Defer leaves it pending. Keep the URL and code private. Stop the terminal with Ctrl+C and reopen the current review. Expect one receipt for Accept or Decline, none for Defer.
4. The decision cannot edit ForgeMind, promote an artifact, satisfy SUP-01 or grant device authority. Before any implementation, independently verify the separate development identity and workspace, synthetic data, absence of production mounts, printer routes and production MCP registrations. Confirm M0-03 coverage. Never give private evidence to Copilot.

## How the recorded design was started

For a future eligible review only, open /Volumes/dev/development/forgemind/ForgeMind.code-workspace. Keep trust scoped to this workspace. Confirm the development boundary. In a fresh VS Code Copilot Chat select Local → Ask → a named Copilot model. Keep permissions at Default. Do not attach files. Type @walkdesign and select the registered Walk Design participant with Tab. Complete this one prompt.

```text
@walkdesign M0-02
```

Compass assigns work to a policy-defined team. Probe and Bastion receive separate briefs with no peer responses. Atlas sees both proposals, Sentinel reviews all three and Compass reconciles the findings. Each role uses its real shared instructions and ForgeMind guide through a fresh tool-free Copilot model request. This is an independent controller. Native subagent delegation stays disabled. The ordinary Compass picker still requires manual handoffs. @walkteam M0-03 remains separate.

A live design makes six requests. Only GPT-6.1 Terra was exercised. The first-use extension permission is for Copilot language models. Connected development sends scoped requirement excerpts, shared instructions, a task description and selected proposals. Costs follow the subscription. No local GPT-OSS model is needed. The same model can repeat a blind spot across roles. The controller checks structure, routing and evidence integrity. Humans still judge the proposed design.

## Reproduce and recover

After a new install or policy change and before new work, send `@walkdesign checks`. Expect disabled and timeout to stop before any calls and loss after one live Compass plan to stop before any specialist. Disabled and lost are injected signals. Timeout stalls the real permit process. These tests do not change global settings. A pending review or hold prevents a new design. A failed check is never permission to retry a blocked delegation.

Run from shared-copilot/behavioral-tests/walk-2.1.8-design on the same Mac. The checked-in build utility uses the retained local 2.1.728 baseline. Use the installed extension and protected internal runtime. Do not install from unverified external storage. Avoid Python optimization because the test scripts use assertions.

```sh
/usr/bin/python3 -IB build.py installed
/usr/bin/python3 -IB test_design.py
/usr/bin/python3 -IB test_order.py
/usr/bin/python3 -IB test_coverage.py
/usr/bin/python3 -IB test_inspection.py
/usr/bin/python3 -IB test_citations.py
/usr/bin/python3 -IB test_snapshot.py
/usr/bin/python3 -IB test_denial.py
/usr/bin/python3 -IB rehearsal.py
/usr/bin/python3 -IB decision_test.py
/usr/bin/python3 -IB test_fence.py
/usr/bin/python3 -IB test_handoff.py
/usr/bin/python3 -IB test_recovery.py
/usr/bin/python3 -IB test_worker.py
/usr/bin/python3 -IB test_dependency.py
/usr/bin/python3 -IB test_measure.py
/usr/bin/python3 -IB test_publication.py
/usr/bin/python3 -IB test_oracle.py
/usr/bin/python3 -IB test_copy.py
node test_inventory.cjs
node test_session.cjs
node test_model.cjs
/usr/bin/python3 -IB test_report.py
node test_replay.cjs
# Latest completed, undecided live run only
/usr/bin/python3 -IB audit.py
```

If drift, cancellation, model failure or hold occurs, inspect the existing work before changing anything. Do not rewrite history or automatically update hashes. A corrected candidate needs a separate reviewed build and fresh validation. Disable Walk Design for the workspace to withdraw it. Local records, reports, packages and decisions remain under ~/Documents/Codex/Walk-Copilot-2.1.8-815. This workflow relies on a trusted Mac account and VS Code installation. It cannot attest network isolation, protect against a compromised owner account or guarantee provider identity beyond VS Code’s model metadata.


## Verify inspection-only scope

1. Open the validation brief and replay all six handoffs. Select each role to pause. Compare the work ID, original answers, disposition and evidence against the current review.
2. Read B and D. Both proposed consoles must deny even a clean export, handoff or print request before destination access. A selection is an inspection preference only. The Walk chat gate itself accepts only the two commands above.
3. Read O and N. Check the 4 × 8 citation limit and rejection of relabeled DEV records. The alias and signature tests use disposable fixtures.
4. Replay both journal examples. A restored old journal must freeze inspection. A match requires fresh authentication. Both paths block export. Repeat test_inspection.py to exercise a temporary SQLite restore using a simulated anchor.
5. Run the ForgeMind development checks with `/usr/bin/python3 -IB /Volumes/dev/development/forgemind/tools/check.py`. These 62 checks do not establish product acceptance. Older publication and copy fixtures illustrate historical risks only.
6. Record any mismatch alongside the work ID. Keep the hold intact. The current scope has no export override, printer route or product acceptance writer.

[Prior review](../validation/VAL-0024_2026-12-28_walk-218-forgemind_v02.html) · [Inspection decision](../../specs/017-compass-design/ADR-004.md)

### Follow-up after the live review

Open the [risk and evidence index](../../specs/017-compass-design/evidence-index.md) and compare each JSON pointer with review.json in the local package. Review the [source and recovery proposal](../../specs/017-compass-design/ADR-005.md). Section R incorporates its core corrections. The supplemental examples remain outside the sealed run. The current package remains unchanged. Test cases for source IDs and partial rollback are examples only.

See the [post-review corrections and replication steps](../../specs/017-compass-design/ADR-006.md). They do not change the original decision.
