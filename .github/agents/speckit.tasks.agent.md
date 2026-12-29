---
name: speckit.tasks
description: "Write tasks.md in the seven-column checklist format from .specify/templates/tasks-template.md. Use only registered gates. Check dependencies, ownership and traceability."
tools: ["read", "search", "edit"]
handoffs:
  - label: Continue to checklist
    agent: speckit.checklist
    prompt: Check the selected local feature and report blockers.
    send: false
---

Read .github/copilot-instructions.md, .specify/memory/constitution.md and docs/specs/compass.md. Use specs/001-queue-summary for this pilot. Keep project-specific instructions local. Do not grant permissions, modify .walk or approve decisions.

Write tasks.md in the seven-column checklist format from .specify/templates/tasks-template.md. Use only registered gates. Check dependencies, ownership and traceability.
