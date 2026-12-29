# Walk 2.1.8 · Compass for ForgeMind M0-02

**Supervised local candidate.** Build 2.1.804 runs alongside the released Walk 2.1.7. The two participants have separate ledgers. Keep both installations and earlier stopped runs. Run remains paused.

**Walk 2.1.8 candidate · Hold** · ForgeMind M0-02 · Work `9fac295678bb4d81ae4ff1345bbe6e30`. No live decision recorded at validation. Open the current review before starting any new work.

## Start with the current review

In ForgeMind.code-workspace press ⇧⌘P and choose **Walk Design: Open current review**. Match the work ID in the [validation brief](../validation/VAL-0024_2026-12-28_walk-218-forgemind_v01.html). A static report cannot record consent.

1. Read Compass’s recommendation and Sentinel’s three improvements. Compare the original Probe test, Bastion control and Atlas contract for a units change. Unknown units must block, a change must invalidate dependent work and the recording fake must receive no device calls.
2. Review all 14 proposed negative tests and eight MCP-04 errors. These are design proposals. No product test is considered executed by this review. Treat unresolved critical findings as blockers. If Hold or Stopped appears, preserve the run and investigate. The operator form is unavailable.
3. For Ready for review only, use **Walk Design: Final work decision (operator only)**. Match the ID and evidence on the private local form. Use your own terminal code within 15 minutes. Accept retains the exact draft locally. Decline closes the item. Defer leaves it pending. Keep the URL and code private. Stop the terminal with Ctrl+C and reopen the current review. Expect one receipt for Accept or Decline, none for Defer.
4. The decision cannot edit ForgeMind, promote an artifact, satisfy SUP-01 or grant device authority. Before any implementation, independently verify the separate development identity and workspace, synthetic data, absence of production mounts, printer routes and production MCP registrations. Confirm M0-03 coverage. Never give private evidence to Copilot.

## Run a new design

Open /Volumes/dev/development/forgemind/ForgeMind.code-workspace. Keep trust scoped to this workspace. Confirm the development boundary. In a fresh VS Code Copilot Chat select Local → Ask → a named Copilot model. Keep permissions at Default. Do not attach files. Type @walkdesign and select the registered Walk Design participant with Tab. Complete this one prompt.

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
/usr/bin/python3 -IB rehearsal.py
/usr/bin/python3 -IB decision_test.py
/usr/bin/python3 -IB test_fence.py
/usr/bin/python3 -IB test_handoff.py
node test_model.cjs
/usr/bin/python3 -IB test_report.py
node test_replay.cjs
# Latest completed, undecided live run only
/usr/bin/python3 -IB audit.py
```

If drift, cancellation, model failure or hold occurs, inspect the existing work before changing anything. Do not rewrite history or automatically update hashes. A corrected candidate needs a separate reviewed build and fresh validation. Disable Walk Design for the workspace to withdraw it. Local records, reports, packages and decisions remain under ~/Documents/Codex/Walk-Copilot-2.1.8-804. This workflow relies on a trusted Mac account and VS Code installation. It cannot attest network isolation, protect against a compromised owner account or guarantee provider identity beyond VS Code’s model metadata.

### What was checked in this build

The live test used GPT-6.1 Terra. Disabled and timed-out permission checks produced zero calls. The revocation drill produced one Compass plan and zero specialists. Run the ForgeMind regression suite separately with `/usr/bin/python3 -IB /Volumes/dev/development/forgemind/tools/check.py`. Its 62 checks cover existing development behavior. Test results in this guide do not qualify a model, the printer or the external drive.

For a repeatable manual check, open the validation brief and select **Replay handoffs**. Pause on any role by selecting its button. Match the excerpt with the original contribution. In the proposed threat model find the units-change test. Verify that a decision for a previous revision cannot authorize export, including after a crash. In proposed ADR G check that a competing process is denied and a missing explanation is allowed. A missing assertion or unresolved objection means the draft needs investigation. Keep the report and its work ID. Never edit a recorded answer.

The test for locking runs only in an empty temporary directory. It checks cooperating processes on the Mac. Actual access controls and power-loss recovery on the configured external drive remain unverified. The design leaves export disabled unless all checks pass.

[Specification](../../specs/017-compass-design/spec.md) · [Verification map](../../specs/017-compass-design/plan.md) · [Build evidence](../../behavioral-tests/walk-2.1.8-design/results.json)

### Why the current design is held

Probe questioned whether a recorded withdrawal of permission survives a restart. Bastion separately questioned how the caller is authenticated and bound to the session. Use the validation brief to compare a restart with and without withdrawal. The two additional examples in test_handoff.py were created after Probe raised this concern. They illustrate the design question and were outside the model requests. The proposed safeguards still need review. Do not resubmit the same prompt to seek a different verdict.
