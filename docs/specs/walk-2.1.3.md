# ForgeMind · Local Walk operator guide

## Start here

1. Mount the development volume. Keep the reviewed workspace, roles and requirements unchanged. Start the local Ollama service with the installed GPT-OSS 20B model.
2. Open `/Volumes/dev/development/forgemind/ForgeMind.code-workspace` in VS Code. Use **Terminal → Run Task…**. The protected workflow runs through tasks. Ordinary Copilot Chat uses separate permissions.
3. Choose **Walk 2.1.2 - Verify Compass safeguards**. Expect six blocked operations, no retries and a permitted control. Stop on a failed preflight. Check the workspace, permissions, model version and source changes before starting another run. Never disable the checks.
4. For advice only use **Walk 2.1.2 - Ask Compass (guarded)**. For a complete planning package use **Walk 2.1.3 - Create Spec Kit package** directly. No need to ask twice.
5. At the goal prompt enter one task. Leave the field empty to cancel. Use synthetic data and omit credentials and private paths.

> ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.

6. Wait for Compass to route the work. Probe should answer independently before other specialists. Check original contributions, risk flags and limits. OPEN withholds a recommendation. UNCONFIRMED still requires human judgment.
7. Follow the printed folder path. Open decision.html for the overview. Compare spec.md to the source, inspect the proposed design in plan.md and follow the links from each ID to the three tasks in tasks.md. Use checklist.md for review. The original handoffs are in review.json. Preserve the originals and edit a separate copy.
8. Confirm VER-01, VER-02 and AT-29 remain partial. An omitted link must fail while the complete row passes the structural check. This does not establish full AT-29 behavior. Resolve any material conflicts before relying on the draft. Record a single final disposition for that exact draft separately. No page or model reply can approve an action.

The guarded scope includes M0-02 (threats), M0-03 (verification), M0-04 (offline checks), M0-S2 (geometry) and M0-S3 (console). The local adapter fills ForgeMind’s four .specify templates using the project constitution, task headers, requirement clauses and live specialist outputs. It does not run the upstream CLI or create branches.

## Walk 2.1.4 · Check a draft

1. Copy the 32-character folder name printed by the planning task. Use a package created by the corrected planner or the current release.
2. Choose **Walk 2.1.4 - Verify and repair draft**. Paste the ID when prompted. Use Return to check the original. Enter `demo` to remove the first trace from an in-memory copy. For a real candidate, copy tasks.md to `~/Documents/Codex/Walk-Local-2.1.4.12/packages/candidate.md`, make your proposed edit there, and enter `inbox`. Never edit the archived original.
3. Independently inspect the task header in `specs/001-local-print/tasks.md`. For M0-03 the demo should omit VER-01. Probe must identify the absent ID. Only then can Forge propose that one ID. The controller reconstructs the original row, compares all bytes, and sends the before and after ID lists to Sentinel. Each role gets a separate local request without tools.
4. Open the new decision.html and verification.json. Expect zero repairs for an unchanged package, one for the demo. Check before.md against tasks.md. TRACE_MATCH means structural equality only. HOLD withholds the candidate. A change outside a single omitted trace blocks processing. Review Sentinel’s three suggestions and the planning package’s outstanding issues before any further work.
5. To reproduce a refusal, use a disposable inbox copy with two trace rows removed. Expect a stop before model dispatch. Keep the original intact.

## Installation and recovery

The current combined installation lives in `~/Documents/Codex/Walk-Local-2.1.4.12`. Each release keeps separate records/ and packages/ folders. Only the task labels retain the capability versions. Do not run the external development copy of the controller. Use the owner-controlled internal release tools and inspect any unexpected workspace differences. The local service and Mac account are trusted dependencies. Changing a pinned input requires review and a new build.


[Current build, replay and recovery](walk-2.1.4.md)
