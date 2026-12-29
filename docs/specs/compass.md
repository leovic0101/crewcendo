# Walk 2.0.3 · Compass and Spec Kit

## Operator path
Open Walk.code-workspace inside shared-copilot. Reload trusted VS Code windows after installation. Under Run Task, select Walk · Compass · analyze, then Walk · Compass · run or resume. Status shows the ordered evidence and eligible tasks. Walk · Compass · verify workflow runs a separate end-to-end trial with throwaway state. Queue summary reads the initialized Walk ledger. No login or service required.

Run from the project root with Python 3.9+ on macOS or Linux. In a fresh disposable package run python3 -I -B walk/conductor.py prepare first if you need an empty queue. No decision is needed to initialize. Never copy the installed private history into a test.

1. Run bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks. Expect 001-queue-summary, research.md, quickstart.md and tasks.md.
2. Run python3 -I -B walk/compass.py plan. Confirm the nine task owners, requirements and dependencies. The provisional critical path is 11 points. Scout, Bastion and Lens each start a tied longest path. The coordinator reports one representative. Execution is serial to avoid conflicting writes.
3. On a clean extraction run python3 -I -B walk/compass.py step. Expect T001 recorded and T002 and T003 eligible. Restart the terminal and run python3 -I -B walk/compass.py run. Verify nine evidence rows, VERIFIED_LOCAL, release_accepted false and live_agents false. Repeating run resumes the same candidate without duplicating evidence. Use test_compass.py for a fresh replay.
4. Run python3 -I -B walk/compass.py status. Compare candidate and records with the last output. A failure blocks downstream gates. Fix the failure without skipping tests. For changed inputs review a new candidate. Do not edit saved evidence or repin automatically.
5. Run the feature quickstart. Confirm ten recipients, no task references and identical ledger head before and after.
6. In a separate test extraction change the owner of T007 to Forge. Plan must stop on drift. Restore the original from the archive. Run python3 -I -B walk/test_compass.py for direct cycle, invalid owner, missing input, stale evidence, rollback and resume tests. Record environment, digest, observed result and discrepancies.
7. For optional manual VS Code validation inspect the picker for the nine speckit.* profiles and ten shared roles. Inspect the task list. Live use requires separate authorization. Never treat an offline check as a live model review.

## Scope and traceability
- W10. Read a fixed pilot from .specify/memory/constitution.md, specs/001-queue-summary and the pinned roster. Local profiles support constitution, specify, clarify, plan, tasks, checklist, analyze, implement and offline taskstoissues drafts. The adapter implements the JSON prerequisite subset for the pilot. No upstream CLI install or Git branch is required. Verify via test_missing, test_coverage, test_clarification, test_altered.
- W11. Validate each owner against the local route policy. Reject duplicate IDs, missing dependencies, cycles, skipped gates and unmapped requirements. See test_cycle, test_owner, test_gate, test_unknown. Task text is data. Only compiled-in checks run.
- W12. Rehearse Compass offers and receipts using disposable 2.0.2 SQLite message queues. No live inbox messages or agent consent. The installed coordinator verifies existing artifacts and runs allowlisted tests. It does not author features or call models. Tests test_resume and test_gate_failure exercise progression.
- W13. Store per-candidate evidence in .walk/compass outside the operator decision database. Serialize steps and replay the ordered hash chain. test_stale_during_run, test_modified_evidence and test_resume cover drift, corruption and replay. This history can be regenerated. It is not in Conductor decision backups. The local checkout, manifest and account must be trusted. Hashes cannot protect against wholesale replacement.
- W14. Keep authority with the human. No autonomous execution, remote issues, publishing or release acceptance. Stop for unresolved decisions and prepare a versioned report under docs/decisions before asking. See test_clarification and test_resume.
- W15. Queue summary requirements FR-001 to FR-004 correspond to test_empty, test_lifecycle, test_privacy and test_integrity respectively. Regression checks include both 2.0.2 suites.

The pilot is deliberately bound to its reviewed artifacts, tests and gate definitions in walk/pilot.json. Additional projects need an explicit mapping and a reviewed manifest. Document checks verify structure. They do not establish independent approval or the quality of research. The existing ten role defaults remain unchanged.

## Rollback
Close the workspace and return to a separate 2.0.2 extraction. The original decision schema and Crawl files are unchanged. Keep the original workspace and backups intact. Never replace live state from a release ZIP.
