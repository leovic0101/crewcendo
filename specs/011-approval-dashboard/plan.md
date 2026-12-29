# Implementation plan

1. Preserve 2.1.4, fingerprint the reviewed history and carry forward all ForgeMind tasks in a separate internal release.
2. Use local locking and SQLite for the decision. Recheck evidence at submission. Expose only an expiring loopback form and static reports.
3. Reuse the guard controls and the exact Verify replay. Test synthetic decisions in a different database. Validate the new build via VS Code and inspect live output.
