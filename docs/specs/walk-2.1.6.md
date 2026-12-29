**28 Dec 2026 · Maintenance** The four existing tasks use ~/Documents/Codex/Walk-Local-2.1.6-m6 with fresh history. Start the Compass workflow once before opening its first dashboard. Offline checks passed. Ollama was not run for this maintenance build. Earlier receipts remain in their original folders. Prior paths below describe the accepted build.

# Walk 2.1.6 · Compass in ForgeMind

**Accepted local release · 27 December 2026** · [Quick start](../GDE-0002_2026-12-27_walk-2.1.6-quick-start_v01.html) · [Manual](../MAN-0003_2026-12-27_walk-2.1.6-user-manual_v01.html) · [Animated workflow](../ARC-0001_2026-12-27_walk-2.1.6-agent-workflow_v01.html) · [Release decision](../decisions/DEC-0010_2026-12-27_walk-216-release_v01.html)

Inspect the latest item using **Walk 2.1.6 - Open work dashboard** before starting another. Only the latest item can receive a decision. Release acceptance leaves the draft decision to the owner.

This is a supervised draft workflow. One goal starts planning, trace checks, one controlled correction, review and a decision report. Only the human can retain or decline the work item. The released 2.1.5 dashboard remains separate.

## Repeat the scenario

1. Mount the development drive and start local Ollama with the pinned GPT-OSS 20B model. Open `/Volumes/dev/development/forgemind/ForgeMind.code-workspace`. Confirm ForgeMind and Shared Copilot appear in Explorer. Use the existing trust scope.
2. Choose **Terminal → Run Task → Walk 2.1.6 - Compass workflow**. The task belongs to the Shared Copilot folder. Use the **Your goal** terminal prompt once. Ordinary Copilot Chat is separate.
3. Enter this example and press Return once.

> ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.

4. Watch the task. Six forbidden routes must stop without workers or retries. Compass selects two or three planning specialists. Probe goes first with no previous specialist output. Compass compares the original statements. Its local controller assembles the four Spec Kit documents and passes their work ID automatically.
5. Each required trace is removed separately on a copy to test detection. One omission proceeds through Probe, Forge and Sentinel. Probe names the missing ID, Forge selects the permitted restoration and the controller reconstructs the original bytes. Sentinel evaluates the result. For M0-03 only, the installed verifier also runs against temporary fixtures, followed by another Sentinel review. No generated code runs.
6. Choose **Walk 2.1.6 - Open work dashboard**. Check the goal, specialists, findings and evidence. In the printed package inspect spec.md, plan.md, tasks.md and checklist.md. Compare before.md with candidate.md when present. The planning decision.html is an intermediate snapshot. The consolidated report in reports/Compass.html governs review.
7. A hold, failed stage or unexpected output means stop and preserve the journal. A matching trace cannot resolve a material planning concern. Compare the original positions with review.json and the proposed deciding test. Correct the cause before a separate request. No automatic retry occurs.
8. Only for an eligible item, the owner can choose **Walk 2.1.6 - Final work decision (operator only)**. Confirm the same ID and evidence in the local page, enter the one-time code and select Accept or Decline. Choose Record final decision once. Defer leaves it pending. Ctrl+C ends the session. Closing a tab alone leaves the link active for up to 15 minutes. Reopen the dashboard to verify the outcome. This decision covers only the draft and grants no release or printer authority.

## Operating limits

The newest work item is the only one offered for decision. Review it before starting another. Earlier snapshots remain historical. Interrupted runs are recorded as stopped. Automatic resume is outside this milestone. A broken journal or package can prevent review. Preserve the complete private installation and investigate drift before continuing.

Use one task ID from M0-02, M0-03, M0-04, M0-S2 or M0-S3. Keep inputs short and synthetic. The adapter fills the local project templates. All roles share a local model with separate contexts. The controller and SQLite database depend on a trusted Mac account. The external task launcher still requires trusted workspace contents. No new trust or model tool permissions are required.

Choose **Walk 2.1.6 - Rehearse workflow in isolation** to test the gate with disposable data. For recovery, keep the private folder under ~/Documents/Codex/Walk-Local-2.1.6 intact. With tasks stopped, the internal tools/build.py supports verify, rollback and enable via /usr/bin/python3 -I -B. Rollback restores the previous Shared Copilot task file only when its current bytes match the installed revision. It preserves the private history.

## Results on this Mac · 27 December 2026

[Read the standalone validation report](../validation/VAL-0017_2026-12-27_walk-216-compass_v01.html) · [Requirements and verification map](../../specs/012-compass-workflow/tasks.md)

The example above reached Ready for review under work ID `a6edbf4894264223ab67fe62cad52d37`. Expect the journal to show Compass, Probe, Atlas, Scribe, Compass, Probe, Forge and two Sentinel requests. Scribe repeated Atlas. Inspect the original contributions before relying on them. Results can vary with inference.

A separate M0-03 prompt covering both the missing and restored states remains held under `0d59f6f839024f1f8901ea356f0e0859`. Atlas encoded ALLOW while Compass read BLOCK. Typographic hyphens also triggered an identifier warning. Four development trials are preserved in private sibling folders suffixed -trial1 and -trial2. No previous hold is overridden by another work item.

To repeat the extended disposable test with an eligible M0-03 item, use a reviewed copy of behavioral-tests/walk-2.1.6-workflow/audit.py from the private installation's bin working directory with /usr/bin/python3 -I -B. It checks the live evidence with an isolated SQLite copy of the decision schema. No operator receipt is created in the actual database. The test requires a loopback listener. Never send the code or link to an agent.
