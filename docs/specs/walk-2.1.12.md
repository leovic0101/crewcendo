# Walk 2.1.12 · Supervised repair · released 30 December 2026
Build 2.1.1201 · [Owner acceptance](../decisions/DEC-0016_2026-12-30_walk-2112-release_v01.html) · [User manual](../crewcendo-manual.html) · [Pre-decision evidence](../validation/VAL-0029_2026-12-30_walk-2112-m004_v01.html) · [Requirements](../../specs/022-supervised-repair/spec.md)

The owner accepted supervised remediation and both CSS fixes with animation retained. M0-04 remains open for citation coverage. M0-02 stays on hold for inspection only. The original review files preserve the state before approval.

For a new eligible task follow the [general coordination guide](walk-2.1.11.md) and use `@walkteam`. This separate, single-use pilot ran in ForgeMind.code-workspace, Local Chat, Ask, default permissions, named Copilot GPT-6.1 Terra. Its recorded prompt was

> @walkfix M0-04 Remediate the motion overrides and hidden evidence gaps on both offline pages. Prepare and verify the bounded test-first repair. Keep the task open for one final human decision.

Compass selected specialists one at a time. Independent Probe before Forge and Sentinel last were mandatory. Lens and Atlas were optional. The participant used fresh Copilot model requests with the shared role instructions and ForgeMind guidance. These calls used one provider identity and separate contexts, without native agent picker sessions, model tools or OS isolation. Approved context goes to cloud Copilot. Offline browser tests do not make development air-gapped.

Forge selected APPLY transparent from three permitted data choices. The controller generated a local test from audited templates, demonstrated failure then success and sent the candidate and results for review. Codex independently audited and copied the exact test into the working tree and added the browser test. No generated instructions were run as code. Agent statements about pending checks describe their access at the time. Later validation is in VAL-0029.

## Recheck on the original Mac

1. In behavioral-tests/walk-2.1.12-repair run `node test_host.cjs` and `python3 -IB test_flow.py`. Expect six host checks and eleven flow tests. Synthetic routes use disposable state. Input drift should stop execution.
2. Run `python3 -IB verify.py "$HOME/Documents/Codex/Walk-Copilot-2.1.12-1201/observations/RUN_ID"` replacing RUN_ID with the full directory name beginning 736c1e4cb735. Expect ten unique receipts and the digest in VAL-0029. This uses the private starting files, captured maps, installation and response records. Keep them local. The verifier requires the recorded journal prefix.
3. Follow ForgeMind docs/agents/m0-04-remediation.md for offline browser and suite checks. Confirm both task maps with `python3 -IB task-map/render.py . --check` in Crewcendo and `python3 -IB tools/task_map.py --check` in ForgeMind.
4. Compare the evidence to DEC-0016. The single owner decision has been recorded. The installation refuses replay. Preserve the existing record. A new live run requires a separately reviewed build, fresh state and current input pins. No reset, automatic release or automatic project acceptance is provided.
