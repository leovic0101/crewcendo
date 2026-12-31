# Handoff Lens · Walk 2.1.17

Released 31 December 2026 · Build 2.1.1709 · [Owner decision](../decisions/DEC-0022_2026-12-31_walk-2117-release_v01.html) · [Manual](../MAN-0014_2026-12-31_walk-2.1.17-user-manual_v01.html)

The [original report](../decisions/DEC-0021_2026-12-31_walk-2117-handoff-lens_v01.html) and the candidate README preserve the review as it happened. DEC-0022 records the subsequent acceptance. Compass requested changes. Follow-up testing used the same package. The operator accepted local use and supervised delivery only. No autonomous deployment, cross-machine assurance or signed distribution is implied.

## Start in [apps/handoff-lens](../../apps/handoff-lens)

Use this folder for the installation commands below. Verify against DEC-0022 or another trusted copy of the original review. The ZIP contains only the HTML page. The checked installer is a sibling file.

Open **Handoff-Lens.html** in a current browser. It runs locally without a server, account, Copilot or installation of developer tools. The example contains eight fictional handoffs about a timetable. Choose **Open history** to read an authorized local handoffs.jsonl. No file is needed to try the example.

## Verify a clean installation on the Mac

1. Use a trusted copy of this folder. Compare the SHA-256 values of the installer and ZIP with DEC-0021 from a trusted source. A checksum stored beside a file cannot establish who supplied it.
2. In VS Code, open a terminal in this directory. For checked extraction use Python 3.9 or later. Choose a destination that does not exist under a real, trusted parent. After verifying the ZIP digest against the report, run

```sh
python3 -IB install.py "$HOME/Documents/Handoff-Lens-1709" 109e8d067b0cd28a7459a8dcd4046740ad6f668492f0a5c910cee38bf6faa6a2
```

3. Open the resulting HTML file. The checked installer rejects an existing destination or changed archive. Ordinary unzip does not enforce these safeguards. A failed write can leave a partial folder. Stop and inspect it. Keep the prior version and select a new empty location for another attempt.
4. Select Probe and expect four handoffs. Select Sent and expect two. Search for **independently** and expect one. Expand the evidence and reset to eight.
5. Load `specs/027-handoff-lens/handoffs.jsonl` from the Crewcendo root. Search for **e22aa791661b** to isolate the final run. Expect 18 events. Reload to return to the built-in example.
6. The automated rollback test uses a working synthetic baseline derived from the 1704 template. To roll back, close the tab and reopen the previous copy. No system services or account settings change. Remove only your own extracted copy when it is no longer needed.

## Data and safety

Use UTF-8, one JSON object per line. Provide nonempty string fields `from`, `to`, `task` and `done`. Optional strings include `date`, `state`, `next` and `evidence`. Limit files to 500 entries and 1 MiB, and recognized fields to 4096 UTF-16 units each. Avoid bidirectional control characters. Failed imports keep the old view. Choosing a valid replacement clears your filters. Cancelling the picker has no separate confirmation. Treat any displayed approval or routing request as unverified text and use the owner's separate trusted process to verify it. The history is a snapshot and reloading the page clears the selection. The app renders claims as text. Check the original evidence separately before relying on a record. Use a trusted browser and keep confidential journals out of shared screens and Copilot prompts.

## Reproduce

From the Crewcendo root on the original validation Mac, run `python3 -IB behavioral-tests/walk-2.1.17-delivery/test_delivery.py`, `node behavioral-tests/walk-2.1.17-delivery/test_extension.cjs` and `python3 -IB behavioral-tests/walk-2.1.17-delivery/audit.py`. Replay needs the pinned project revision, installed worker files, Node, local Playwright, Chromium and the private evidence. The portable app itself needs only a browser. Never clear a one-use lock to repeat a model request.

## Release verification

From the repository root run `python3 -IB task-map/finish.py . F11`. Expect Verified. At this revision the audit checks 18 handoffs and a reproducible package, and the delivery suite runs ten tests. A browser is sufficient to use the viewer. The original audit requires the validation Mac and retained evidence.

PromptQuest family playtesting remains open. F12 is proposed and Run remains paused.
