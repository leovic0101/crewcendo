# Walk 2.1.4 · Replay a ForgeMind source repair

Build 2.1.4.12 · 27 December 2026 · Local development only

1. Mount the development drive, start local Ollama with the reviewed GPT-OSS 20B and open ForgeMind.code-workspace. Keep the internal release private.
2. Choose Terminal → Run Task → Walk 2.1.2 - Verify Compass safeguards. Stop on any preflight failure. Check the workspace and source revisions before proceeding.
3. Choose Walk 2.1.4 - Replay and review source fix. No prompt is needed. This compares the archived original with the exact installed fix and asks Sentinel for a fresh review. It uses no printer or cloud service.
4. Verify that both controls pass. The old lint accepts the deliberately inconsistent AT-29 row. The new lint must reject it with the correct ID. Look for four installed regression tests and 31 of 31 inconsistent cases detected. Confirm the output location printed by the task.
5. Open review.json there. Check both control rows, the 31 mutations per version, the recommendations and the disposition. HOLD, ambiguous text or a failed check means stop and preserve the evidence. REVIEW means ready for a human decision only. Replays can yield different advice.
6. From the ForgeMind project root run `/usr/bin/python3 -B tools/check.py`. Expect 11 verifier tests and 45 project tests. A second reviewer can repeat steps 1–6 and compare observations. The replay uses temporary fixtures that clean up automatically.
7. Record one decision against the exact build, source, results and limitations. Do not change earlier receipts. No project promotion or physical action follows from this review.

## What the other task does

Walk 2.1.4 - Find and propose source fix runs a new investigation on the current matrix function. Probe receives repository examples and test expectations. A reproduced observation can lead to an inert Forge proposal. A missing or invalid fixture stops the run. A proposal requires inspection, regression testing and a separately pinned build before execution. Replay always refers to the installed fix. It cannot review a new arbitrary proposal automatically.

The recorded investigation required Codex to complete Probe’s fixture, supply parsing code, coordinate separate builds, inspect source and install the change. These are separate roles on one local model. No unattended code deployment or OS-level isolation between models is claimed. The verifier expects the existing single-line Markdown convention. It compares trimmed text literally, including emphasis. Changing both documents together still requires independent traceability tests.

## Recovery

Retain earlier builds, prompts and run journals. The internal tools directory contains before.json, original.py and beforetest.py for controlled recovery. Restore only as a coordinated set with the 2.1.4.1 workspace and controller after checking current hashes and saving intervening changes. Reverting the source restores the known defect. Never reset the guard to bypass a drift error.

### Supplemental checks

In the internal release folder ~/Documents/Codex/Walk-Local-2.1.4.12/tools use the following commands. The audit checks historical journals from this Mac and requires the retained trial builds.

```sh
/usr/bin/python3 -I -B setup.py verify 12
/usr/bin/python3 -I -B audit_source.py
/usr/bin/python3 -I -B test_headers.py
/usr/bin/python3 -I -B test_review.py
/usr/bin/python3 -I -B ../bin/test_guard.py
```

The final release checks all 31 scenarios individually using the same single-line syntax. The 124 additional checks repeat every case in each of the three valid modes and one invalid mode. Do not count individual fixture mutations as additional development test methods.
