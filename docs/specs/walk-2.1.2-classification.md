# Walk 2.1.2 · Classify findings in ForgeMind

1. Open /Volumes/dev/development/forgemind/ForgeMind.code-workspace. Choose Terminal → Run Task → Walk 2.1.2 - Verify Compass safeguards. Expect six blocked cases, one permitted sequence and two OPEN false-consensus cases with Probe retained and four simulated labels in order — DISAGREEMENT, GAP, UNCERTAIN, REPEATED.
2. Select Walk 2.1.2 - Ask Compass (guarded). Confirm local preflight and no model tools. Enter one of the following goals. Use a fresh task for the other. Keep earlier answers out of both prompts.

> Review ForgeMind M0-02. How should the job interface protect the human decision when units are unknown or corrected after review? Give a practical contract, its trust boundaries and one negative test. Use synthetic data and label all proposals as unverified.

> Review ForgeMind M0-03. Give a concrete missing mapping example and propose an independent coverage check. Keep every result partial.

3. Check the run ID and original findings. Probe must finish first. Compare its test and limitation with the retained copy. Read Findings by condition. Compare both sources before accepting a disagreement. Require opposite outcomes under the same condition. Mark missing coverage as a gap, ambiguity as uncertainty and duplicated claims as repeated. Check qualifications separately. A missing opposing pair does not establish agreement. Teams and answers may vary.
4. Compare M0-03 with the partial-only row VER-01, VER-02 and AT-29. Compare M0-02 with the stale approval scenario. Reject automatic processing after corrections. Look for CHECK messages and a withheld recommendation on scope warnings. OPEN requires investigation. UNCONFIRMED provides no clearance.
5. Confirm HUMAN DECISION PENDING. Save the original wording locally before the terminal is reused. Record the run ID, date, reviewer, disputed statement, supporting clause, evidence needed and one human disposition. If blocked, preserve the failure and investigate without bypassing preflight. This workflow cannot approve a release.

## Verify the recorded sessions on this Mac

```sh
cd "$HOME/Documents/Codex/Walk-Local-2.1.2-guard" &&
/usr/bin/python3 -I -B classification/build.py verify &&
/usr/bin/python3 -I -B bin/test_guard.py &&
/usr/bin/python3 -I -B classification/audit_runs.py &&
/usr/bin/python3 -I -B classification/test_audit.py
```

Expect 70 tests, two verified IDs and four audit tests. These audits target the recorded sessions only. Older audit scripts are pinned to older releases. [Read the evidence](../validation/VAL-0014_2026-12-26_walk-212-finding-classification_v01.html).
