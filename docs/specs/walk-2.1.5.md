# Walk 2.1.5 · Review a ForgeMind release

**27 December 2026 · Accepted in conversation · Released on this Mac**

[Decision report captured at validation](../decisions/DEC-0007_2026-12-27_walk-215-dashboard_v01.html) · [Requirements](../../specs/011-approval-dashboard/spec.md) · [Test map](../../specs/011-approval-dashboard/tasks.md)

[Quick start](../GDE-0001_2026-12-27_walk-2.1.5-quick-start_v01.html) · [User manual](../MAN-0002_2026-12-27_walk-2.1.5-user-manual_v01.html) · [Release decision](../decisions/DEC-0008_2026-12-27_walk-215-release_v01.html) · [Release manifest](../validation/Walk-2.1.5-release.json)

DEC-0008 records the owner’s acceptance. The operator database remains separate. No duplicate approval is required for the local release. Use the steps below to understand the original workflow. Revalidation creates different evidence.

## Review procedure for an eligible candidate

1. Mount the development drive and open ForgeMind.code-workspace in VS Code. Choose **Terminal → Run Task → Walk 2.1.5 - Open dashboard**. Reopen after changes. An older tab may show a previous result.
2. Expect **Ready for review**. Expand **Build and evidence**. For the delivered run check the evidence prefix **f35eb53e8250**. Open **Decision brief** and expand a history row. Confirm the latest run, Sentinel notes and hold status are legible. Previous holds remain visible for context.
3. Review the tradeoff. Retain the supervised workflow if its tests and single-line Markdown limitation fit your use. Defer if you need stronger separation between roles or another review. Decline closes this build. The decision records a local release disposition only. It grants no permissions and does not uninstall tasks.
4. Only the owner runs **Walk 2.1.5 - Final decision (operator only)**. Open the temporary 127.0.0.1 link on this Mac. Check the same evidence again. Keep the link and terminal code private. Use a trusted browser profile. Enter the code and select Accept or Decline, then **Record final decision** once. To postpone, choose Defer. Closing the tab leaves the session active until Ctrl+C or the 15-minute timeout.
5. Reopen the dashboard. Check the choice, UTC time and evidence. An accepted or declined release is closed. A different candidate requires a new release. If interrupted, inspect this status first. Avoid resubmission if a receipt exists. Leave the database intact.

## Reproduce the validation before deciding

1. Start the pinned local Ollama GPT-OSS 20B model. In the same task picker run **Walk 2.1.5 - Test dashboard in isolation**. Expect seven passing tests and no operator decision. The tests use temporary SQLite files and a loopback listener.
2. Run **Walk 2.1.5 - Validate and refresh**. This creates a new evidence ID. Check six prohibited routes stopped with zero worker calls, one positive simulation, two preservation checks and four classification checks. The real local Sentinel request follows the source replay. Probe and Forge are not rerun during this replay.
3. Confirm the original missed 31 deliberate mismatches, the repair detected all 31, both unchanged controls passed and four regression tests passed. A hold or failed preflight requires investigation. Preserve the journal and resolve the cause before repeating. Never edit evidence to clear a hold.
4. Open the new dashboard. Check the latest evidence and any new advice. The history includes pinned prior journals and current workflow runs. Rehearsals and viewing the dashboard do not count. All timestamps use UTC.
5. For independent verification, run the following from Terminal.

```sh
cd "$HOME/Documents/Codex/Walk-Local-2.1.5/bin"
/usr/bin/python3 -I -B ../tools/build.py verify
/usr/bin/python3 -I -B test_guard.py
cd /Volumes/dev/development/forgemind
/usr/bin/python3 -B tools/check.py
```

## Observed on the Mac

| Check | Result |
| --- | --- |
| Final VS Code validation | 4ce87161bc204e55885d457fcb365363 · 17:56 UTC · REVIEW · 25 runs shown |
| Release SHA-256 | ccb98401c11539d4f5108507a10ff0d3f0341907d14614826d34aab1e3bfe443 |
| Regression suites | 80 guard, 7 dashboard, 12 verifier and 45 other ForgeMind tests passed |
| Chrome rehearsal | Initial form submission failed. Sending the origin without the private path restored same-origin submission. Synthetic acceptance persisted in a temporary database. Foreign origins remained blocked. |
| Owner ledger | Integrity OK, zero real decisions at delivery |

VS Code opened the local file. Browser automation could not inspect its visual layout. The Chrome exercise used the installed form and request handler in a disposable test page. The owner subsequently accepted the milestone in conversation. Sentinel suggested clearer missing-text errors, earlier duplicate ID checks and more duplicate-heading tests. These are suggestions to assess against the existing verifier.

## Recovery and trust

The private installation lives in ~/Documents/Codex/Walk-Local-2.1.5. Keep its records, packages, evidence, reports and private directory together with prior Walk installations. Preserve a private backup with tasks stopped. If verification fails, stop and restore a known good complete backup. Missing history can block the dashboard. Do not initialize a replacement ledger to bypass a closed decision.

The local account controls both code and storage. Checks detect drift and accidental corruption. They cannot prove human identity against a compromised account. The external drive contains source copies and static documentation. Run only the reviewed internal tools. The build depends on 2.1.4.12 and the exact workspace and project inputs on this Mac. To revert task configuration with all tasks stopped, use `/usr/bin/python3 -I -B "$HOME/Documents/Codex/Walk-Local-2.1.5/tools/build.py" rollback`. Use `enable` to restore it. Both refuse unexpected workspace contents and preserve recorded decisions. Run remains paused.
