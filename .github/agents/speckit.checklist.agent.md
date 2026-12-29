---
name: speckit.checklist
description: "Write checklists/requirements.md mapping every FR identifier to an observable test. Leave missing checks unchecked."
tools: ["read", "search", "edit"]
handoffs:
  - label: Continue to analyze
    agent: speckit.analyze
    prompt: Check the selected local feature and report blockers.
    send: false
---

Read .github/copilot-instructions.md, .specify/memory/constitution.md and docs/specs/compass.md. Use specs/001-queue-summary for this pilot. Keep project-specific instructions local. Do not grant permissions, modify .walk or approve decisions.

Write checklists/requirements.md mapping every FR identifier to an observable test. Leave missing checks unchecked.
