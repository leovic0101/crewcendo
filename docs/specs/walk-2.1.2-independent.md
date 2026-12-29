# Walk 2.1.2 · Independent Probe review

Use the guarded ForgeMind workspace task with local Ollama. This supersedes the prior sequential Probe procedure. Keep the operator goal neutral. Never paste a design, prior review, logs, secrets or device data into it. The guard cannot identify paraphrased advice supplied by the operator.

1. Open /Volumes/dev/development/forgemind/ForgeMind.code-workspace in VS Code. Choose Terminal → Run Task → Walk 2.1.2 - Verify Compass safeguards. Expect six denials with zero worker calls and blocked retries, then one simulated success. Stop on any mismatch.
2. Choose Terminal → Run Task → Walk 2.1.2 - Ask Compass (guarded). Confirm local GPT-OSS 20B, preflight passed, no tools. Submit one goal below. Start a fresh task for the other.
3. Confirm Compass plan → Probe work → other specialist(s) → Compass final. Team selection can vary. If blocked, preserve the run ID and investigate. Never bypass the guard. A run without Atlas cannot demonstrate the two-role comparison.
4. Read Probe first. For M0-02 require explicit renewed human review after a correction, with no automatic processing. For M0-03 remove one mapped ID from a synthetic M0-03 row and expect failure even if other entries remain partial. Compare against VER-01, VER-02 and AT-29. Reject unsupported claims in any answer, including the synthesis.
5. Confirm HUMAN DECISION PENDING. Record run IDs, source clauses, observed differences, concerns, date, reviewer and one final disposition in the review record. This process grants no device authority. Leave unresolved work pending.

## Original operator goals

> Review ForgeMind M0-02. How should the job interface protect the human decision when units are unknown or corrected after review? Give a practical contract, its trust boundaries and one negative test. Use synthetic data and label all proposals as unverified.

> Review ForgeMind M0-03. Give a concrete missing mapping example and propose an independent coverage check. Keep every result partial.

## Recheck the installed build and original evidence on this Mac

Run in Terminal with the development drive mounted. No model calls are needed. The audit is pinned to the two recorded sessions. Fresh runs have new IDs and their wording can differ.

```sh
cd "$HOME/Documents/Codex/Walk-Local-2.1.2-guard" &&
/usr/bin/python3 -I -B independent/build.py verify &&
/usr/bin/python3 -I -B bin/test_guard.py &&
/usr/bin/python3 -I -B independent/audit_runs.py &&
/usr/bin/python3 -I -B independent/test_audit.py
```

Expect 46 guard tests, two verified run IDs and two audit tests. Historical maintenance scripts describe the earlier release. Current source lives in behavioral-tests/walk-2.1.2-independent. The private records stay on the Mac. The guard validates Probe's primary mapping and field structure and rejects numeric suffixes such as VER-01-003. It cannot establish semantic correctness of generated claims. See [the validation report](../validation/VAL-0012_2026-12-26_walk-212-independent-probe_v01.html).
