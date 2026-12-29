# Walk 2.0.7 · Final local pilot

## Start
Use the internal /Users/leo/Documents/Codex/Walk-Local-2.0.7/Walk-Control.code-workspace. Keep the previous installation intact. The reviewed shared-copilot source under /Volumes/dev/development/shared-copilot is required for normal operation. Use the internal workspace, never a controller from the ownership-disabled USB checkout. Do not use recovery mode for acceptance.

In VS Code use Tasks → Run Task → Walk 2.0.7 · Open dashboard. The HTML is a read-only snapshot. Reopen to refresh. To repeat all checks, choose Run full validation before reviewing. From the trusted installation the equivalent commands are:

    /usr/bin/python3 -I -S -B launch.py center.py open
    /usr/bin/python3 -I -S -B launch.py center.py validate
    /usr/bin/python3 -I -S -B launch.py center.py resume
    /usr/bin/python3 -I -S -B launch.py center.py review

## Single final review
1. Check the version and candidate in DEC-0003 against the terminal. Confirm all six test groups passed. Review a representative task, the queue requirements and the recovery scope.
2. Select Remediation → Sentinel veto. The four feature tests passed but a broadened state filter failed the policy check. Select Retry ceiling to see the three-proposal stop. Safety stops are expected results.
3. Verify that the accepted scope is the supervised local shared-copilot pilot. The ten role adapters run fixed code. Live LLM execution, general code generation, publishing, production deployment, physical operations and future phases are excluded. The browser and assistant cannot give consent.
4. Choose Final review · operator only when ready. Type ACCEPT once to confirm the manual checks and the displayed release, DECLINE to reject it, or press Return to defer. The prompt expires in 15 minutes. Changed evidence, another operator, pending work or a second decision must stop. Reopen the dashboard and compare the archived evidence identifier. Revalidation after a recorded choice shows the original decision as historical when the evidence differs. No repeat decision is taken for the identical build.
5. Record discrepancies privately. A decline or an unresolved security concern requires a reviewed new build. Do not erase a decision, reset the retry count or regenerate a trust pin to make a check pass.

## Recovery
- Interrupted worker: close duplicate tasks. Choose Resume interrupted work. Check the run ID. A reserved proposal is not issued again. If the result is INTERRUPTED_REPAIR, inspect the operator record and start a new controlled trial only when appropriate. An orphan directory is moved under private/quarantine-* and never used as evidence. No automatic deletion.
- Validation interrupted between jobs: resolve any pending work, then rerun full validation. Only a complete record is eligible. A missing key, drifted source or modified report blocks approval. Restore known-good inputs under operator control and retain the failed evidence.
- Lost checkout or controller: use the separate Walk-2.0.7-recovery.zip. Compare its SHA-256 with the independently retained checksum list before extraction. Extract to a fresh private internal directory on a compatible Mac. Do not overwrite an existing installation. Set its top-level mode to 0700, verify the launch.py checksum and run full validation using the commands above. Expect RECOVERY CHECK ONLY, no external history comparison and a blocked final review. No operator keys, decision history, model secrets or project data outside the reviewed fixture are included. Do not remove the recovery marker. The recovery bundle rebuilds the tested pilot, not user data. For real history recovery use separately protected operator backups and reconcile the last trusted evidence before authorizing use.
- Keep the prior 2.0.4 internal SQLite recovery point and the prior Walk controllers. A same-drive ZIP cannot survive disk loss. Keep an independent copy of the verified recovery kit and its checksum on trusted storage. The original external disk still ignores ownership. No files on that disk are trusted as runtime authority.

## Security boundaries
This build requires Apple's compatible Python 3.9, macOS sandbox tooling and an owner-controlled internal filesystem. The launcher checks runtime bytes and rejects unexpected task arguments before importing controller code. It needs a trusted installation and separately verified distribution checksums. A compromised account, administrator, disk failure or wholesale rollback can defeat local controls. Protect the operator account and its backups. No software-only test proves power-loss behavior or independently identifies a human.


# Walk release review · local shared-copilot pilot
This is an engineering assessment. No external assessor or live model attestation is claimed.

| Requirement | Enforced behavior | Reproduction |
|---|---|---|
| W32 | Check an anchored file manifest before dispatch. Refuse modified controller inputs, redirects, loose permissions, and unexpected task arguments. | Hardening checks 01–07. Compare against the separate launch checksum. |
| W33 | Fail closed on missing or shared private keys and redirected project history. Keep operator state on the internal drive. | 08–10. Test only on disposable data. |
| W34 | Match role, assignment, process, source digest and allowed input. Never execute arbitrary candidate text or change tests. | 11 plus 12 identity checks, 16 repair checks, six scenarios. |
| W35 | A forced stop preserves task identity and retry limits. Quarantine interrupted scratch without reusing it. | 12–13, 18 plus resume rehearsal. |
| W36 | Lock final decisions, archive the exact reviewed HTML, separate historical approvals from new evidence, verify gate order and block recovery-mode approval. | 14–17 plus 16 dashboard checks and a disposable operator rehearsal. |
| W37 | Rebuild independently using the reviewed fixture, without credentials or inherited approval. | Restore ZIP in a new directory, validate, confirm final review blocked. |

## Residual risks and improvements
1. High impact, local-account compromise. Replacing both launcher and checksums could undermine all ten workers. Detect drift using an independently stored checksum. Recovery requires a trusted reinstall. High confidence in file-level detection, no guarantee against an administrator. Bastion should evaluate independently signed distributions before wider use. Verify a replaced launcher fails before importing local code.
2. High impact, loss of a disk. The fixture rebuild is repeatable, but the separate operator history is not in it. Loss of private history can require manual reconciliation. Anchor should maintain a separate encrypted backup and periodically compare restored decision IDs and event heads. Keep recovery credentials outside the project.
3. Moderate impact, unsupported macOS changes. Updated sandbox rules may prevent every worker from starting. This is immediately detectable during preflight and reversible by reverting to a supported environment. Probe should repeat the denial matrix after OS updates and verify the system never falls back to unrestricted execution.

No new model subscription or hosted service is required. Operational cost is the time to maintain the pinned runtime, keep independent backups and rerun recovery tests. Defer wider deployment if independent identity, provider isolation or full disaster recovery of user data is required.
