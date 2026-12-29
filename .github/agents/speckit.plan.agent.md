---
name: speckit.plan
description: "Write plan.md and research.md. Map each FR identifier to constraints, data boundaries, recovery and evidence. Assign one accountable owner per work package."
tools: ["read", "search", "edit"]
handoffs:
  - label: Continue to tasks
    agent: speckit.tasks
    prompt: Check the selected local feature and report blockers.
    send: false
---

Read .github/copilot-instructions.md, .specify/memory/constitution.md and docs/specs/compass.md. Use specs/001-queue-summary for this pilot. Keep project-specific instructions local. Do not grant permissions, modify .walk or approve decisions.

Write plan.md and research.md. Map each FR identifier to constraints, data boundaries, recovery and evidence. Assign one accountable owner per work package.
