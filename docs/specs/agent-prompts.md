# Crewcendo · Agent prompt guide

Walk 2.1.13 · [Supervised build](walk-2.1.13.md) · [Project documents](../project-documentation.html) · [Repair guide](walk-2.1.12.md) · [User manual](../crewcendo-manual.html) · [Operator guide](walk-2.1.11.md)

For project setup ask Compass to include the standalone executive summary and architecture and design guide in the initial plan. Scribe and Atlas maintain them. The @walkbuild example in the manual is a locked historical request.

In ForgeMind Local → Ask, choose a named Copilot model and send one line such as `@walkteam T29 Draft a verification plan with acceptance evidence and human checks.` Check eligibility on the map first. Compass chooses the specialists. Use the offline replay for the locked M0-04 run. Both CSS fixes were accepted with animation retained. The separate @walkfix installation is locked. For the remaining citation issue, use a fresh planning prompt on an eligible task only, for example `@walkteam M0-04 Plan failing citation tests for unsupported section text, headings and captions on both offline pages. Include passing controls. Keep the task open.` Stop if the controller reports a lock or drift.

The role picker examples below are for manual conversations.

Previous guide · Walk 2.1.8 · 28 December 2026 · [Interactive guide](../GDE-0004_2026-12-28_shared-agent-prompts_v01.html)

Open the correct workspace, start a fresh Copilot Chat, choose a role in the agent picker and paste a prompt. Replace bracketed fields. Verify attachments. Use only approved development context. Never paste secrets, private reports, credentials or real designs. The prompts below grant no new permissions.

## First chat · Compass

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

As Compass, summarize Q-01 in one sentence. Choose the next agent, write the exact neutral brief I should give them, and explain how I will recognize a good answer. Do not delegate or make changes.
```

Check the example independently. The count is two and every job is unchanged. Keep the expected answer out of Probe’s prompt.

## Pick a role

- **Compass** · Plan work and choose the team

- **Atlas** · Compare designs

- **Scout** · Research a claim

- **Probe** · Find defects independently

- **Forge** · Implement a bounded fix

- **Bastion** · Assess security boundaries

- **Sentinel** · Challenge a proposal

- **Lens** · Improve the user experience

- **Anchor** · Plan reliable operations

- **Scribe** · Explain and document

## Compass · Plan work and choose the team

A feature needs a plan or a decision is stuck. Planning files only.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Plan a backlog item for the queue count. Choose the smallest team, identify the requirement to clarify first, and write a neutral verification brief. Separate what we can check automatically from what a person must inspect.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/compass.md when available. Use [approved evidence].

Turn [goal] into a small delivery plan against [requirement IDs]. Identify dependencies, choose the minimum useful specialists and explain why. Give each an outcome-neutral brief, inputs, deliverable and stop condition. Keep independent checks separate. Mark routine steps and critical decisions. Finish with one acceptance checklist. Do not claim that another agent ran.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Atlas · Compare designs

You need an interface, architecture choice or prototype plan. Design and scoped prototypes.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Compare counting pending jobs on demand with maintaining a cached count. Show how concurrent changes and recovery affect each. Recommend one approach for a single-user prototype and identify when to revisit it.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/atlas.md when available. Use [approved evidence].

Compare two feasible designs for [capability] under [constraints]. Diagram the trust boundaries, data flows and failure paths. Define inputs, outputs, error cases and recovery. Compare maintenance, operating cost and migration effort. Recommend one option and propose a small experiment that could disprove it.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Scout · Research a claim

You need evidence before choosing an option. Read and search.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Assess the claim that a queue counter needs a cache. Use only the exercise below. Identify which statements have evidence, what measurements are missing, and the smallest benchmark that could settle the decision.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/scout.md when available. Use [approved evidence].

Investigate [claim] using [approved sources]. Cite the exact file, section, version or date for each material finding. Separate observation, inference and unresolved questions. Look for contrary evidence. Rank options by evidence quality, cost and long-term fit. State what needs outside verification. Do not invent sources.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Probe · Find defects independently

You want an unbiased test or reproduction. Tests and fixtures only, execution when authorized.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Independently derive the expected result for the supplied queue. Propose cases that distinguish compliant from noncompliant behavior. Include a clean control and a clear test for unintended state changes. Do not assume an implementation.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/probe.md when available. Use [approved evidence].

Independently derive observable tests from [requirement] and [permitted inputs]. Do not use a proposed fix, reviewer diagnosis or another agent’s answer. Include a clean control and edge cases. Give inputs, actions, expected behavior, actual evidence if available, and a minimal reproduction. Distinguish a gap from a confirmed failure.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Forge · Implement a bounded fix

A confirmed defect or approved task is ready for code. Code, tests and execution when authorized.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Given a function that returns the length of the entire queue, explain the smallest correction consistent with the requirement. Show pseudocode and a regression test in chat. Predict the before and after results and mark them as predictions.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/forge.md when available. Use [approved evidence].

Plan a fix for [observable defect] under [requirement]. Identify a failing regression test, the smallest change, exact local verification commands and rollback steps. Explain how to distinguish predicted behavior from observed evidence. Do not implement the plan.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Bastion · Assess security boundaries

You need a defensive threat model or review of permissions. Read and search.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Review a proposed count badge shown to signed-in users. Identify possible information exposure, the authorization boundary and a safe test for two users with separate queues. State what policy remains unspecified.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/bastion.md when available. Use [approved evidence].

Threat-model [capability]. Map actors, assets, flows and trust boundaries. For each material risk, give the trigger, impact, preventive control, remaining exposure, accountable human role and a safe synthetic negative test with a positive control. Identify any authority that should be removed. Do not probe live systems.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Sentinel · Challenge a proposal

A design or change needs adversarial review before acceptance. Read and search.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Review a proposal to recompute the count only on page load and show it to everyone. Challenge two or three failure scenarios and recommend at least three feasible improvements with evidence, owners and checks. Distinguish a missing policy from a proven defect.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/sentinel.md when available. Use [approved evidence].

Review [proposal or diff] against [requirements] with an adversarial security and architecture lens. Analyze two or three credible failure scenarios using your full review checklist. Provide at least three distinct improvements with evidence, owner, feasible action, tradeoff, verification and expected outcome. Separate confirmed defects from uncertainty. Preserve dissent and give an advisory verdict, never approval.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Lens · Improve the user experience

People may misunderstand a state, decision or recovery step. Read and search.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Review a badge that says “3” and changes to “0” when the queue cannot load. Suggest exact wording for current, empty, stale and unavailable states. Give a keyboard and screen-reader test and a short human comprehension task.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/lens.md when available. Use [approved evidence].

Walk through [user task] as [audience]. Show the happy path, empty state, failure and recovery. Identify misleading wording, accidental actions and accessibility barriers. Recommend specific copy and layout changes. Define keyboard, screen-reader and comprehension checks with observable pass criteria.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Anchor · Plan reliable operations

You need reproducible setup, monitoring or recovery. Operational files and execution when authorized.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Prepare a recovery drill for a queue count that stops updating after restart. Identify what to observe, how to verify the source of truth without changing jobs, when to stop and what proves recovery.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/anchor.md when available. Use [approved evidence].

Prepare a runbook for [service and environment]. Identify prerequisites, least privilege, readiness checks, failure signals, rollback triggers, recovery steps and integrity checks. Name the operator and test the plan on paper against [failure scenario]. Flag unknown recovery targets. Do not deploy or change infrastructure.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Scribe · Explain and document

A decision, workflow or test needs a human-readable record. Specifications and documentation.

### Practice

```text
Standalone training exercise. Follow the repository and role instructions. Use only this fictional example as exercise data and answer in chat. No additional file access, commands, external calls or changes.

Q-01 says the badge counts jobs in the QUEUED state without changing any job. The sample contains job A (QUEUED), job B (CANCELLED) and job C (QUEUED).

Write a short help entry explaining the pending count. Give a reproducible three-job example, expected display and a troubleshooting step. Do not claim that the feature has shipped or passed a test.
```

### Project template

```text
Work only in [repository] on [task ID]. Follow the repository instructions and .github/role-guides/scribe.md when available. Use [approved evidence].

Draft a guide for [audience] using [approved evidence]. Lead with the task and first action. Include prerequisites, numbered steps, expected results, failure recovery and a short verification checklist. Map requirement IDs to evidence. Clearly label proposals, tested behavior, open risks and decisions reserved for a person.

Return your answer in chat. Read and search only. No edits, commands, external actions or approval. Flag unsupported assumptions and stop at a decision that changes scope, authority, safety or cost.
```

## Team workflow

Ordinary picker handoffs are manual. Review and send the prepared text yourself.

1. Ask Compass to define the outcome and select only the roles needed. For brainstorming, ask for three approaches, including the simplest, and one reason to reject each.
2. Start Probe in a fresh chat with the requirement and neutral inputs only. Keep Atlas’s solution, suspected failures and prior verdicts out of that session. Request a separate Bastion review when a trust boundary is involved.
3. Give Atlas the independent findings to compare options. Use Scout for disputed facts and Lens for human decisions. Record unresolved assumptions.
4. Only in an authorized development task, ask Forge for the smallest change. Have Probe verify the result and Sentinel review the diff independently. Ask Anchor about recovery and Scribe for a reproducible guide.
5. Return the original findings to Compass. Resolve blockers before a single final human decision. Escalate earlier if safety, access, cost or scope changes. Never treat an agent verdict as human approval.

### Neutral handoff · Select the receiving agent

```text
Continue [task ID] in [repository] as [receiving role]. The requirement is [observable outcome]. Use only [approved references]. The agreed scope is [scope]. What remains unresolved is [question]. Produce [deliverable] with evidence, limitations and next steps. Read and search only. No changes, execution or acceptance.
```

### Reconcile findings · Select Compass

```text
Compare the original findings below against [requirement and scenario]. Group repeats even when wording differs. A conflict requires incompatible conclusions under the same conditions. Separate conflicts, missing evidence and uncertainty. Preserve the source and strongest evidence for each claim. Propose a discriminating test and explain what still needs human judgment. Give a recommendation and its cost. Keep all holds intact. Reply only in chat.

[Paste reviewed, non-sensitive findings here.]
```

Use the following only in a separate, authorized development project. Replace the read-only template with this prompt. Supply exact paths and a test command. Keep Probe limited to test files. Never use this for the held ForgeMind review.

### Implementation · Select Forge

```text
In [repository], implement [specific change] to satisfy [acceptance criterion]. Follow the local instructions. Reproduce the failure first. Make the smallest fix and rerun the regression test.

I authorize changes only to [specific files] for [task ID] in [development copy]. Use synthetic fixtures and run only [specific offline tests]. Stay within your role and repository permissions. Show the diff summary, actual results, limitations and rollback. Do not commit, push, deploy, send data externally or record acceptance. Stop if broader access is required.
```

## ForgeMind · Inspection only

Walk 2.1.8 build 2.1.815 is released for supervised local orchestration. ForgeMind M0-02 is held and inspection-only. No implementation, acceptance, export, slicing, transfer or printer operation is authorized.

Open ForgeMind.code-workspace. Press ⇧⌘P and choose Walk Design: Open current review. Confirm Hold and work ID dd501e994b3d4977a6e764498e214c14. This is the fastest way to see the recorded evidence without another model call. Leave the work decision closed.

### Optional project question · Select Compass

```text
Use only the forgemind root. Review M0-02 in specs/001-local-print/tasks.md against SEC-01 and the applicable part of AT-23 in spec.md. Follow AGENTS.md and the repository’s Compass guide. Keep the existing design on hold and inspection-only.

Explain the task in plain language. List the evidence needed for each open requirement, what remains unknown, and one safe next review step. Cite file paths and sections. If the saved review is unavailable, say so. Do not infer approval or claim anyone else ran.

Read and search only. Reply in chat. Do not edit, run commands, start another review, access private records, use external services or contact a device.
```

The recorded workflow used Local → Ask, GPT-6.1 Terra and the registered @walkdesign participant. The exact prompt was `@walkdesign M0-02`. The controller routed Compass → Probe → Bastion → Atlas → Sentinel → Compass. The existing hold prevents a new review. Changing models or adding instructions cannot clear it. This fixed route does not coordinate arbitrary tasks.

For specification-driven work, Spec Kit prompts are a separate menu. In ForgeMind, type / and look for /speckit.analyze to inspect consistency. For a future authorized feature, /speckit.specify, /speckit.plan and /speckit.tasks support the specification, plan and task list. They can change files. Keep the current held work inspection-only.

## Troubleshooting

**The agent is missing** · Check the workspace file and chat.agentFilesLocations. This Mac uses /Volumes/dev/development/Crewcendo/agents. Check that the project’s .github/copilot-instructions.md and .github/role-guides/ are available. Reopen the intended workspace. Avoid widening trust or copying agent definitions.

**Compass gave me briefs to pass along** · That is expected in the ordinary picker. Select the next role and send a scoped brief. For independent checks, start a fresh chat. The Walk Design participant has a fixed route for M0-02 only.

**The answer sounds confident but lacks proof** · Ask for exact file paths and sections, the test actually run, observations versus predictions and remaining uncertainty. If the agent lacks permission, ask for a verification procedure.

**The prompt asks for too much access** · Cancel the action. Narrow the paths and expected output. Read-only wording guides behavior but cannot enforce security. Check the role’s tools and host permissions. Do not enable automatic approval to make a prompt work.

**Copy does not work** · Select the prompt text and copy it manually with ⌘C on Mac or Ctrl+C elsewhere. Pasting into chat is a separate step. Check any bracketed fields before you send.
