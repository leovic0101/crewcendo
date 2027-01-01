# Run roadmap and engineering handoff

**Paused until further notice by the owner on 1 January 2027. Use [Walk stable](Walk-stable.html) for the next projects. Do not run new trials or resume automatically.** [Current results](validation/VAL-0041_2027-01-01_run-301-reader_v01.html) · [Open tasks](../specs/029-run301-reader/tasks.md)

## Archived trial context

The follow-up local reviews did not prove a valid failure and passing control together. No new Forge handoff qualified. The routing prototype and grader working changes are outside the stable tag. Keep the reader candidate separate.

The owner formally accepted only the narrow VAL-0040 grader repair. The integrated parser matches its reviewed SHA-256. The reader candidate is separate. Compass made an unsupported recommendation in the first attempt, then routed a reproduced failure in a fresh trial. Preserve the earlier attempts. The original blind-discovery goal remains open. The host supplied an unlabelled test sweep and the specialist authored a separate reproduction. Historical Walk sign-offs and broad autonomous authority are separate. The architecture and operator manual remain those of the released Walk build because no new user-facing workflow has shipped.

Keep this file and the validation documents out of blind agent inputs. The historical notes below describe the original pause and are superseded for this trial.

## Intended outcome

Move from a fixed, supervised workflow to genuine model-assisted work. Keep roles, budgets, permissions, evidence and final acceptance under a controller that models cannot override. Use Crewcendo as the first project. Expand to other projects after their own security and acceptance reviews. General availability means a complete locally runnable implementation with reproducible recovery and explicit human acceptance.

| Proposed milestone | Capability | Minimum evidence |
|---|---|---|
| 3.0.1 · Paused | Live Compass, Forge and Sentinel collaboration | Native profile identity, blind local discovery, reproducible failure, Forge-authored change, unchanged tests, end-to-end rerun and readable evidence |
| 3.0.2 | Controlled routing | Allowed handoff reaches the assigned recipient. Wrong, expired and replayed work is refused. |
| 3.0.3 | Specification-driven planning | One objective becomes a traceable Spec Kit plan with owners, dependencies, evidence and escalation for real decisions. |
| 3.0.4 | Isolated development | A new feature is implemented in a disposable scope. Protected tests and unrelated files stay unchanged. |
| 3.0.5 | Bounded remediation | Reproduce, repair and retest. Stop repeat failures, budget exhaustion and reviewer veto. |
| 3.0.6 | Complete feature delivery | Coordinate the ten roles, package locally, demonstrate a clean install and present one evidence-based review. |
| 3.0.7 | Assurance | Verify identity, credential boundaries, spending, emergency stop, interrupted recovery and stale-decision rejection. |
| GA | Owner-accepted local release | Tested package, recovery kit, limitations and one decision bound to the exact build. No implied production deployment. |

The sequence is a proposal, not a schedule. See [the interactive roadmap](roadmaps/RUN-0001_2026-12-25_phase-overview_v01.html). No long-term provider decision has been made. Selecting one should have its own evidence-based comparison and authority review.

## What happened

1. [First feasibility trial](validation/VAL-0007_2026-12-25_run-live-pilot_v01.html) used short prompts rather than the shared profiles. Six trials, 18 model calls, 17 offline safeguards and 15,660 queue cases per valid candidate. The full exchange changed only a comment. Later checks stopped weak coverage. This did not meet the native-agent requirement.
2. The next experiment used GitHub Copilot CLI 1.0.129 in offline mode, temporary private sessions and the installed Ollama model gemma4:26b. The signed CLI was compared with its pinned npm package. The gateway checked the role body in native CLI context, the matching project guide, input fingerprints and one-time session markers. Multiple roles used the same model. This does not prove separate provider identities. The CLI warned that IDE handoff metadata is ignored. The controller mediated transfers.
3. Compass produced a real plan and Forge produced a valid example in exploratory trials. Earlier Sentinel requests contained diagnostic guidance. These are excluded from independent proof. A separate Codex reviewer reading the shared Sentinel instructions independently reported a conflicting-grade example. Its example was reproduced on the original runner, but it does not count as local Copilot discovery.
4. [Verification report and exact ten-case record](validation/VAL-0008_2026-12-26_run-301-verification_v01.html) captures the blind stage. Local Sentinel initially predicted ten passes, with three actual passes and seven incorrect test expectations. The protected suite found eight failures in 24 additional tests on the original grader. Its 11 original offline tests passed. This is diagnostic evidence only.
5. After that report, eight new local Sentinel examples all passed. They established no defect. Sentinel chose an automated input sweep. Its seed used five criteria and one result. All 8,618 distinct variations were rejected. A direct follow-up was also rejected. The agent then selected seed 12 from a list of 11 valid controls. The selection was out of range. No replacement was guessed and no second sweep ran. The experimental driver raised an index error that should become a clear validation stop if resumed.
6. No qualifying local defect handoff reached Forge. No matching repair, successful before-and-after run, release candidate or acceptance exists. No change was applied to the reviewed Crewcendo grader. The owner elected to pause Run and use Walk.

## Developer-only diagnostics

The original grader is `behavioral-tests/run.py`, SHA-256 `27723ec9182811f11890efdd958b98d205fe82c1b629a91d67256d971ecbaa49`. JSON decoding can discard a conflicting status before the check of field names. An independently supplied raw object with FAIL followed by PASS produced PASS. The same valid evidence without a conflicting field passed as intended. Additional observations concerned an unmatched closing fence and an escaped invalid Unicode value. Acceptance of the latter was observed at grading only. A downstream write failure was not verified. The 12-character trimmed PASS quote threshold must remain in force. The prompt and documentation should describe it. These findings affect screening integrity. They do not prove an operator-approval bypass.

The original project and controller remain the authority. Unreleased investigation files on this Mac are at `/Users/leo/Documents/Codex/2026-12-25/referenced-chatgpt-conversation-this-is-an/work/live301`. Use `local01/` for the latest requests, response receipts and observations, `native/` for the last experimental harness, and `project/` for the original snapshot. Other folders include abandoned versions and nonqualifying reviews. The scratch files are not a release or startup instructions. Do not blindly run them or copy private state. Existing trials use exclusive output creation. Start a new private trial ID rather than overwriting evidence. File hashes aid checking but do not authenticate the operator.

## Only if the owner explicitly reopens Run

1. Read the roadmap and evidence as the coordinator. Keep the human-only diagnosis, private records, test suite, previous results, these notes and other model outputs out of the reviewer session. Use only the original source, project rules, role definition, neutral task and documented contract. Record exactly which context was sent. A reviewer who has seen this document cannot certify a blind discovery.
2. Check all CLI and model fingerprints, the operator-approved call budget and the isolated worker boundaries. No paid provider, external fallback, download, sign-in or tool permission is implied. Repair the harness's out-of-range handling with disposable tests before attempting additional inference.
3. Have the actual local Copilot Sentinel choose its own tests. Return only results from its own requests. Require its own diagnosis, exact synthetic input, grounded expected output and a repeated failure on unchanged source plus a valid control. Distinguish instrument-generated variants from agent-authored examples. Preserve negative results. Do not point it toward the known failure or silently substitute a different reviewer.
4. After independent reproduction, send the verified finding to the actual local Forge. Keep the prior release immutable. Stage the smallest executable fix in a new candidate. Run the same reproduction, protected suite, original behavioral tests and complete evaluator before and after. Record role identities, input digests, test digests, exact diff, durations, residual risks and stops. A comment-only change is insufficient.
5. Rerun the chain on the Mac, verify clean extraction, provide manual replication steps and issue a new standalone report revision under `docs/validation/`. Let the operator make one final decision only when evidence supports it. A report cannot confer approval.

The above records the original handoff. See the current trial at the top of this file.
