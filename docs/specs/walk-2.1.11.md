# Crewcendo · Compass for development tasks

Use [the Crewcendo manual](../crewcendo-manual.html) and [migration notes](../crewcendo-migration.md) for local build 2.1.1103. The original release evidence below belongs to build 2.1.1102.

Released 30 December 2026 · Build 2.1.1102 · [Manual](../MAN-0008_2026-12-30_walk-2.1.11-user-manual_v01.html) · [Executive summary](../executive-summary.html) · [Decision](../decisions/DEC-0015_2026-12-30_walk-2111-release_v01.html). M0-04 remains open for remediation of motion overrides and hidden evidence. [Validation report](../validation/VAL-0028_2026-12-30_walk-2111-m004_v01.html) · [Requirements](../../specs/021-task-coordination/spec.md)

## Start in VS Code

1. Open ForgeMind.code-workspace on the enrolled Mac. Use the ForgeMind folder’s docs/task-map.html to find an open or in-progress development task. Review its dependencies first. Held, blocked, completed, gate and human-owned entries are unavailable. An unresolved prerequisite limits the result to advice.
2. Create a new chat. Choose **Local → Ask**, default permissions and a named GitHub Copilot model. The live test used GPT-6.1 Terra. Leave hooks enabled. Use the installed Crewcendo Team participant (@walkteam). The ordinary Compass picker still uses manual handoffs.
3. Send one line in the form `@walkteam TASK-ID optional objective`. Use up to 600 characters after the ID. No attachments, credentials, private designs, tool requests or runtime data. The objective goes to the Copilot provider together with scoped development material. Each run can use five to eleven model requests. No local-model fallback is configured.
4. Watch for a check mark and a new revision at every transfer. Reload the browser if necessary. The separate Team Task Maps watcher writes the HTML. The controller must verify it before dispatch. A transfer records a handoff, not completion.
5. Inspect the final answer and open the matching private review.html under ~/Documents/Codex/Walk-Copilot-2.1.11-1103/private/ in Finder. Match the short run ID and inspect original replies, especially dissent. Treat generated code as untrusted text. Record one explicit human decision against the run and evidence. The participant cannot approve changes or record product acceptance.

### Example prompts for future work

- `@walkteam T29 Draft an automated traceability check and a manual fallback. Identify the evidence needed before execution.`
- `@walkteam M0-06 Propose a test-first geometry implementation using synthetic inputs and list unresolved prerequisites.`

These examples show the syntax. No live run of these examples is implied. Pick a current eligible task. Do not replay the recorded M0-04 request.

## How Compass chooses

Compass selects up to five distinct specialists. Probe independently evaluates the original task with no previous agent returns. Only after Probe can Forge draft an implementation. Atlas, Anchor, Bastion, Lens, Scout and Scribe are available for design, operations, security, UX, research and writing. Sentinel challenges the work last. Each specialist returns to Compass. The host makes isolated Copilot language-model requests with the actual shared role and project instructions. Agents receive no tools, network research, shell, filesystem write or device capability. Scout can only analyze supplied material.

The controller handles any eligible task on the pinned ForgeMind map. Every task gets its objective, task description, references, matched requirements, dependency state and guidance. Only M0-04 has extra source evidence in context.json for this build. Other tasks may yield a plan or proposed diff with gaps. The controller cannot fetch arbitrary files, run proposed code, apply patches or onboard another workspace through chat.

## If a run stops

Preserve the last receipt and private directory. Check the workspace, enabled hooks, named model, input changes and Team Task Maps output. Resolve any critical decision with the owner. No automatic retry. An identical request on the same build is locked, including interrupted requests. Never clear the lock, change wording to bypass a stop or widen permissions. New backlog content, context, code or project enrollment needs a separately reviewed build with updated pins. Only tracking files can change during a run.

## Repeat the checks without Copilot

From behavioral-tests/walk-2.1.11-team run `node test_host.cjs`, `python3 -IB test_policy.py` and `python3 -IB test_flow.py` on the enrolled Mac. The tests use pinned inputs and disposable workspaces. For the live evidence use `python3 -IB verify.py "$HOME/Documents/Codex/Walk-Copilot-2.1.11-1102/observations/289f7fe86d36d571f75c7efd1a17bb5882bfa0eb06ed336e6942e8767f5d31c7"` with assertions enabled. The check detects mismatches between records. It cannot attest against a compromised Mac account.

For the separate motion control experiment, use a fresh empty directory. Run `python3 -IB /path/to/motion.py /Volumes/dev/development/forgemind` then `node /path/to/motion.cjs PLAYWRIGHT_MODULE CHROMIUM_EXECUTABLE /Volumes/dev/development/forgemind` using local absolute paths. The unmodified page should pause and remove motion. The synthetic copy should demonstrate the gap until the validator is fixed. No product file changes.
