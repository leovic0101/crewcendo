# Walk 2.1.15 · Supervised independent verification

Build 2.1.1504 · Released 31 December 2026 · [Owner decision](../decisions/DEC-0019_2026-12-31_walk-2115-release_v01.html) · [Manual](../crewcendo-manual.html)

## What was accepted

One prompt in the trusted Crewcendo workspace used Local → Ask with GPT-6.1 Terra. Compass dispatched Probe for execution and blind diagnosis, then Sentinel for adversarial review. Six verified handoffs led to one human decision. The shared roles used separate requests on one Copilot account. This release covers a fixed pair of inputs and a protected suite only.

[VAL-0034](../validation/VAL-0034_2026-12-31_walk-2115-isolation_v01.html) preserves the original pre-approval report and prompt. Its pending status describes the time of capture. DEC-0019 supersedes that status. Builds 1502 and 1503 were superseded. The final run is 647a53831509.

## Reproduce the checks on the original Mac

1. Open Crewcendo.code-workspace. Confirm the sibling PromptQuest checkout contains the original engine from commit eef0887. Keep private records under ~/Documents/Codex/Walk-Copilot-2.1.15-1504 outside Git.
2. From the Crewcendo root run `python3 -IB behavioral-tests/walk-2.1.15-verify/test_verify.py`. Expect eight tests including timeout, unexpected failure retention and interface denial.
3. Run `python3 -IB behavioral-tests/walk-2.1.15-verify/audit.py`. Expect A unchanged, B negative and six task map revisions ending at 271462ce4f1d. The checker reconstructs the pre-completion task checkbox in memory, verifies the original prompt digests and repeats the local runs.
4. Run `python3 -IB task-map/finish.py . F9`. Expect Verified. Open the roadmap and inspect F9. F10 remains proposed.
5. If any check fails, retain the receipts and report the discrepancy. Do not replay the one-use chat, reset the lock or change the pins. A fresh clone alone cannot recreate the private run.

## Boundaries and maintenance

The controller checks the workspace, hooks, pinned inputs and route. Probe can choose a sample order only. Each native worker applies a deny-by-default macOS profile before reading the sample. The QuickJS allocation limit is 8 MiB. It does not cap total process memory. The CPU limit is two seconds and the parent timeout is four seconds. A crash can leave partial evidence. Treat incomplete runs as inconclusive. Local hashes do not authenticate the operator.

The local build used QuickJS 2026-06-04 from https://bellard.org/quickjs/quickjs-2026-06-04.tar.xz with SHA-256 b376e839b322978313d929fd20663b11ba58b75df5a46c126dd19ea2fa70ad2a. The source archive, compiled worker, VSIX and private session data are excluded from this source release. The original setup script documents the one-use build and requires the original pre-run inputs. The isolated worker has no general shell. Live model requests sent selected project context to Copilot.

PromptQuest remains open for family playtesting. F10 repair work and the paused Run phase require separate direction.
