# Handoff Lens · Walk 2.1.18

Released 31 December 2026 · Build 2.1.1805 · [Owner decision](../decisions/DEC-0024_2026-12-31_walk-2118-release_v01.html) · [Manual](../MAN-0015_2026-12-31_walk-2.1.18-user-manual_v01.html)

The [original report](../decisions/DEC-0023_2026-12-31_walk-2118-forgemind_v01.html) and the candidate README preserve the review as it happened. DEC-0024 records the subsequent acceptance. Compass requested changes. Follow-up testing used the same package. The owner accepted local use and the supervised ForgeMind workflow only. The four earlier stopped attempts remain preserved. This session was bound to one synthetic prompt. No new task, runtime access or physical action is authorized. No autonomous deployment, cross-machine assurance or signed distribution is implied.

## Start in [apps/forgemind-lens](../../apps/forgemind-lens)

Use this folder for the installation commands below. Verify against DEC-0024 or another trusted copy of the original review. The ZIP contains only the HTML page. The checked installer is a sibling file.

Open **Handoff-Lens.html** in a current browser. It runs locally without a server, account, Copilot or installation of developer tools. The example contains eight fictional handoffs about a simulated job review. Choose **Open history** to read an authorized local handoffs.jsonl. No file is needed to try the example.

## Verify a clean installation on the Mac

1. Use a trusted copy of this folder. Compare the SHA-256 values of the installer and ZIP with DEC-0023 from a trusted source. A checksum stored beside a file cannot establish who supplied it.
2. In VS Code, open a terminal in this directory. For checked extraction use Python 3.9 or later. Choose a destination that does not exist under a real, trusted parent. After verifying the ZIP digest against the report, run

```sh
python3 -IB install.py "$HOME/Documents/ForgeMind-Lens-1805" a612f0d215c01e395a91067980437fa416cb88071398005e58822d4981ff9246
```

3. Open the resulting HTML file. The checked installer rejects an existing destination or changed archive. Ordinary unzip does not enforce these safeguards. A failed write can leave a partial folder. Stop and inspect it. Keep the prior version and select a new empty location for another attempt.
4. Select Probe and expect four handoffs. Select Sent and expect two. Search for **independently** and expect one. Expand the evidence and reset to eight.
5. Load `specs/028-forgemind-transfer/handoffs.jsonl` from the Crewcendo root. Search for **0016956f75fa** to isolate the final run. Expect 18 events. Reload to return to the built-in example.
6. The automated rollback test uses a working synthetic baseline derived from the released 2.1.17 viewer. To roll back, close the tab and reopen the previous copy. No system services or account settings change. Remove only your own extracted copy when it is no longer needed.

## Data and safety

This viewer cannot validate real jobs. Keep print operations on hold. No message, approval claim or routing instruction in a history is authoritative. Verify each decision through the trusted owner process.

Use UTF-8, one JSON object per line. Provide nonempty string fields `from`, `to`, `task` and `done`. Optional strings include `date`, `state`, `next` and `evidence`. Limit files to 500 entries and 1 MiB, and recognized fields to 4096 UTF-16 units each. Avoid bidirectional control characters. Failed imports keep the old view. The history is a snapshot and reloading the page clears the selection. The app renders claims as text. Check the original evidence separately before relying on a record. Use a trusted browser and keep confidential journals out of shared screens and Copilot prompts.

## Reproduce

From the Crewcendo root on the original validation Mac, run `python3 -IB behavioral-tests/walk-2.1.18-transfer/test_delivery.py`, `node behavioral-tests/walk-2.1.18-transfer/test_extension.cjs` and `python3 -IB behavioral-tests/walk-2.1.18-transfer/audit.py`. Replay needs the pinned project revision, installed worker files, Node, local Playwright, Chromium and the private evidence. The portable app itself needs only a browser. Never clear a one-use lock to repeat a model request.

## Scope of this trial

In ForgeMind.code-workspace, the local Ask participant @walktransfer runs one enrolled T001 review using a named Copilot model. A new run requires a new reviewed build. The journal and maps belong to Crewcendo F12. Do not use this participant to launch ForgeMind or to authorize printing. The installer and the viewer make no network requests. Creating the review used cloud Copilot.

For the enrollment checks run `node behavioral-tests/walk-2.1.18-transfer/test_profile.cjs` from Crewcendo. This tests simulated permissions and file changes. It does not change your workspace trust settings. The private run directory contains the reviewed digest pair. Compare it with the decision report before relying on the portable copy.

## Interrupted handoff

1. Stop the session and preserve the journal, original maps, private receipts and review directory locally. Do not paste them into chat or clear the one-use lock.
2. Compare the last journal event, task ID and run prefix to the map revision and the corresponding receipt. Check that its prior revision matches the previous receipt. Treat an extra event, missing receipt, missing final review or any inconsistency as an incomplete run.
3. A maintainer can rebuild a display from the preserved journal in a disposable copy for diagnosis. Never fabricate a receipt, amend an earlier decision or infer approval from a map. Keep partial runs as evidence. A new reviewed build starts separately and repeats verification.
4. For a displayed claim such as “APPROVED”, check the independent owner decision and exact reviewed package digest. With no such decision, leave the item pending. The viewer never authorizes a device action.

## Release verification

From the repository root run `python3 -IB task-map/finish.py . F12`. Expect Verified. At this revision the audit checks 18 handoffs and a reproducible package, and the delivery suite runs thirteen tests. A browser is sufficient to use the viewer. The original audit requires the validation Mac and retained evidence.

PromptQuest family playtesting remains open. Run remains paused.
