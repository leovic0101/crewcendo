# Walk 2.1.8 · Compass for ForgeMind M0-02

**Supervised local candidate.** Build 2.1.810 runs alongside the released Walk 2.1.7. The two participants have separate ledgers. Keep both installations and earlier stopped runs. Run remains paused.

**Walk 2.1.8 candidate · Hold** · ForgeMind M0-02 · Work `8c0b1883c34c4c7fb07f5dbdd00217b5`. No live decision recorded at validation. Open the current review before starting any new work.

## Start with the current review

In ForgeMind.code-workspace press ⇧⌘P and choose **Walk Design: Open current review**. Match the work ID in the [validation brief](../validation/VAL-0024_2026-12-28_walk-218-forgemind_v02.html). A static report cannot record consent.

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
/usr/bin/python3 -IB test_coverage.py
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

If drift, cancellation, model failure or hold occurs, inspect the existing work before changing anything. Do not rewrite history or automatically update hashes. A corrected candidate needs a separate reviewed build and fresh validation. Disable Walk Design for the workspace to withdraw it. Local records, reports, packages and decisions remain under ~/Documents/Codex/Walk-Copilot-2.1.8-810. This workflow relies on a trusted Mac account and VS Code installation. It cannot attest network isolation, protect against a compromised owner account or guarantee provider identity beyond VS Code’s model metadata.

### What was checked in this build

The live test used GPT-6.1 Terra. Disabled and timed-out permission checks produced zero calls. The revocation drill produced one Compass plan and zero specialists. Run the ForgeMind regression suite separately with `/usr/bin/python3 -IB /Volumes/dev/development/forgemind/tools/check.py`. Its 62 checks cover existing development behavior. Test results in this guide do not qualify a model, the printer or the external drive.

For a repeatable manual check, open the validation brief and select **Replay handoffs**. Pause on any role by selecting its button. Match the excerpt with the original contribution. In the proposed threat model find the units-change test. Verify that a decision for a previous revision cannot authorize export, including after a crash. In proposals F and G check that a competing process is denied and a missing explanation is allowed. A missing assertion or unresolved objection means the draft needs investigation. Keep the report and its work ID. Never edit a recorded answer.

The test for locking runs only in an empty temporary directory. It checks cooperating processes on the Mac. Actual access controls and power-loss recovery on the configured external drive remain unverified. The design leaves export disabled unless all checks pass.

[Specification](../../specs/017-compass-design/spec.md) · [Verification map](../../specs/017-compass-design/plan.md) · [Build evidence](../../behavioral-tests/walk-2.1.8-design/results.json)

### Reproduce the three security checks

1. In the shared test directory run the recovery check above. Two child processes exit on different sides of a commit. Expect both cases to pass. Confirm old authority is denied after the history record is appended. This covers SQLite process recovery on temporary storage. A power interruption and a real export remain untested.
2. Run the session test. Confirm an independently generated key with a copied cookie fails and one concurrent use succeeds. Check expiry, substitution and replay. This models a registered session only. Test login and key registration in the product separately.
3. Run the worker test on this Mac. It creates dummy files and a short-lived loopback listener. Verify the unrestricted control succeeds before trusting the denial results. The restricted process must still calculate a span of eight and return LIMIT for the oversized example. If Mac confinement cannot start, stop. Do not disable protections to pass.
4. Compare H, I and J in the package with the results above. Check that denied attempts appear in the proposed audit while the separate fake device log stays empty. Preserve any contrary findings. A human review of the design cannot qualify the eventual application.

[Prior held review](../validation/VAL-0024_2026-12-28_walk-218-forgemind_v01.html)

### Check independent mediation

Review proposal K alongside D. Only the proposed authority process can write the journal and publish an export. Both consoles must use the same candidate ID and the configured destination. A worker should never be able to change the audit file or open the authority socket. Run the synthetic intake tests to check missing reviews, altered files and incomplete decision records. They use simulated admission flags. No system accounts or privileges were added.

[Earlier held controller record](../../behavioral-tests/walk-2.1.8-design/history/804/results.json)

### Check the export policy before deciding

Read E, H, M, N and O together. For this demonstration a positive handoff check would apply only to a specific reviewed synthetic pair at the instant checked. It cannot prevent another app from using a previously copied file. The journal can refuse all later checks. Run test_copy.py to compare those outcomes. Confirm the report never claims that copied bytes have been disabled.

The proposal requires independent control over the reference inventory and the fixture signing key. The signature tests use throwaway keys. No one has been assigned to hold a real key. No export is authorized. If that operating model is impractical, keep the demonstration inspection-only until a revised, reviewed design addresses it.

[Proposed human responsibilities](../../specs/017-compass-design/responsibilities.md) include a supplemental mapping of agents to the roles proposed in the design. No role has been assigned to a person or granted authority.

### Follow-up documents

The [measurement decision](../../specs/017-compass-design/ADR-001.md) and [storage and error proposal](../../specs/017-compass-design/ADR-002.md) address issues raised during review. Neither replaces the original answers or clears a hold. Read them alongside the owner matrix before deciding how to scope a future revision.

[Coverage and DEV evidence proposal](../../specs/017-compass-design/ADR-003.md) records the key-count reproduction and proposed fixes outside the sealed review.
