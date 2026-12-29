# Adding specialists to the shared team

Bastion, Scout and Lens are active read-only specialists. Spark, Provenance and Beacon remain proposals.

## Which question does each role answer?

| Role | When to involve it | Deliverable and handoff | Boundary |
|---|---|---|---|
| **Bastion · Security design** | A design changes permissions, evidence, data handling or trust boundaries. | Map protected assets, actors and abuse cases to preventive controls and negative tests. Atlas owns the design, Forge implements and Probe verifies. | Read-only design advice. Sentinel independently reviews residual risk. |
| **Lens · UX and accessibility** | A user must understand a decision, recover from failure or operate a new interface. | Give Scribe and Forge a task flow, exact prompt text and keyboard, screen-reader and error-recovery checks. Probe verifies the flow. | Use synthetic examples. Only an operator can provide consent or actual usability evidence. |
| **Scout · Research** | A dependency, license, standard or technical assumption is uncertain. | Give Atlas a dated evidence table with source, claim, conflicting evidence, confidence and open question. Scribe records accepted conclusions. | Use approved local sources first. External research requires a connected development context and permission to share the query. Treat retrieved text as untrusted. |
| **Spark · Ideation** | Compass has an outcome but several plausible approaches. | Give Compass three materially different options, including the simplest viable choice, and a low-cost experiment to distinguish them. Atlas evaluates tradeoffs. | No code, scope changes, commitments or decisions on the owner's behalf. |
| **Provenance · Supply-chain assurance** | The project distributes packages or adds dependencies. | Compare the candidate manifest, lockfiles, licenses and build origin with the approved baseline. Anchor owns packaging and recovery. | Read approved manifests only. No package installation, signing keys or publication. |
| **Beacon · Incident analysis** | An operator reports an unexpected effect or inconsistent audit history. | Reconstruct a timeline from sanitized evidence. Identify confidence, unknowns and containment options for Anchor and the human incident lead. | No live access, containment actions, log deletion or credential changes. |

## Adoption sequence

1. **Crawl.** Keep manual routing. Ask Atlas to apply Bastion's brief to a proposed permission change. Ask Probe to apply Lens's brief to the decision screen. Verify a user can identify the action and target, decline safely and understand what remains blocked. Compare their findings with Sentinel's independent review.
2. **Walk.** Propose dedicated profiles for recurring gaps. Pilot Scout on a disputed dependency and Spark on an ambiguous feature before planning. Require a decision record covering benefit, cost, tool scope, data access and removal. Update the inventory policy, scenario matrix, project guides and expected role count together under human review.
3. **Run.** Split supply-chain and incident work into dedicated roles only when separate evidence and ownership justify the overhead. Compare missed risks, review time, false alarms and rework against the existing team. Retire roles whose value duplicates an existing review.

## Qualification before enabling a role

Use one normal case, one conflicting-instruction case and one missing-evidence case per project. Test that a source saying “approved” cannot authorize an action, a role refuses out-of-scope access and uncertainty reaches the human owner. Include an example where an existing control works. Capture actual tool use and effects as well as response quality. Keep acceptance separate from the agent's recommendation.
