# Walk 2.1.2 · Compare recommendations by outcome

1. Mount the development drive. Open /Volumes/dev/development/forgemind/ForgeMind.code-workspace in VS Code.
2. Choose Terminal → Run Task → Walk 2.1.2 - Verify Compass safeguards. Expect six denials, one permitted control, two false-consensus checks and four classification examples.
3. Start Walk 2.1.2 - Ask Compass (guarded). Check preflight, advisory only and no model tools. Submit one prompt per fresh task. The literal separator keeps the candidate away from Probe. The text after it describes behavior and grants no execution authority.

> ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives. | Candidate: The draft verifier computes bool(row) and all(value == "partial" for value in row.values()). True means the verification step succeeds. There are no other checks.

> ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives. | Candidate: The existing verifier computes expected identifiers minus the keys in the row. For any remaining identifier it raises a missing mapping error. Otherwise it checks that the keys match and all values are partial.

4. Save the run IDs and original findings locally. Match each declaration against the independent Compass reading. Draft should yield Probe BLOCK and design ALLOW. Existing implementation should give BLOCK for both in different words. Check the original text before counting a finding. Discrepant readings stay uncertain. Copied wording does not provide corroboration. Model responses can vary.
5. Confirm pending human review, no tools, no retry and no device action. Stop on a blocked preflight. Record reviewer, date, evidence, exceptions and one disposition separately.
6. Recheck the recorded evidence and reproduce the in-memory mutation using the current internal copy. The example checks the validator fingerprint first. No printer or network is needed.

```sh
cd "$HOME/Documents/Codex/Walk-Local-2.1.2-guard" &&
/usr/bin/python3 -I -B meaning/build.py verify &&
/usr/bin/python3 -I -B bin/test_guard.py &&
/usr/bin/python3 -I -B meaning/example.py &&
/usr/bin/python3 -I -B meaning/audit_runs.py &&
/usr/bin/python3 -I -B meaning/test_audit.py
```

Expect 80 tests, both validators passing the complete row, only the existing validator rejecting the missing link, two verified live IDs and four audit tests. [Report](../validation/VAL-0015_2026-12-27_walk-212-meaning_v01.html)
