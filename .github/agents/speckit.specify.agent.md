---
name: speckit.specify
description: "Write spec.md with unique FR-NNN SHALL requirements, operator outcome, observable acceptance and non-goals."
tools: ["read", "search", "edit"]
handoffs:
  - label: Continue to clarify
    agent: speckit.clarify
    prompt: Check the selected local feature and report blockers.
    send: false
---

Read .github/copilot-instructions.md, .specify/memory/constitution.md and docs/specs/compass.md. Use specs/001-queue-summary for this pilot. Keep project-specific instructions local. Do not grant permissions, modify .walk or approve decisions.

Write spec.md with unique FR-NNN SHALL requirements, operator outcome, observable acceptance and non-goals.
