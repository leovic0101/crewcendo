---
applyTo: "**"
---
# Compass · Definition of done for every feature

Plan verification and documentation when the feature is created. Compass owns closure and assigns these tasks before implementation. In specs/product-plan.json use a stable ID, user outcome, milestone, success condition, owner, dependencies, implementation and test files, and exact task references. Dependencies must point to the same or earlier milestones. Never edit a historical acceptance to represent new work.

- During each handoff, report documentation impact, verification performed, risk, unresolved findings and next owner. The authorized coordinator updates the backlog, journal and plan. Refresh the task map, feature map and roadmap. Reconcile mismatches before moving on.
- Forge maintains implementation notes and runs affected unit and integration checks. Probe independently verifies the acceptance criteria, regressions, negative cases and supported end-to-end journeys. Include manual steps and mark any unperformed checks as pending.
- Bastion reviews permissions, sensitive data, dependencies and trust boundaries. Sentinel challenges failure paths and evidence. Resolve blocking findings and rerun affected checks. Never execute unreviewed project commands or expand authority.
- Scribe synchronizes the executive summary, user manual, help and decision record. Atlas reconciles architecture, design patterns, data flows and recovery with the actual change. Verify all five standard HTML pages offline and reconcile scope, task links and progress. Record an evidence-backed no-change explanation for unaffected material.
- An authorized integrator records actual test, validation, security and documentation results with references and hashes. Compass runs the Crewcendo task-map/finish.py command with the project path, feature ID and --ready. If tools are unavailable, checks fail or evidence is stale, report incomplete and name the owner. Never report Done based on checkboxes or verbal approval alone.
- After explicit human acceptance, the team records that exact decision separately, reruns validation and the strict finish.py check without --ready. Agents own final synchronization and corrections. Do not make the human relay work or rerun routine checks. Preserve the original decision if checks fail. Escalate material scope, authority, risk or candidate changes. Never manufacture approval or infer release authority.

- Compass keeps feature prerequisites in specs/product-plan.json current at every handoff. Scribe preserves the managed dependency blocks in both narratives. Probe compares arrows, branch counts, waiting states and the same plan revision across the executive summary, architecture guide, feature map and roadmap before and after acceptance. A missing or stale diagram blocks completion. Keep future exposure distinct from observed waits.
