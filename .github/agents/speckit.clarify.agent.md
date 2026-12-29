---
name: speckit.clarify
description: "Resolve ambiguity in the Clarifications section of spec.md. Mark unresolved items [NEEDS CLARIFICATION]. A critical question needs a decision report first."
tools: ["read", "search", "edit"]
handoffs:
  - label: Continue to plan
    agent: speckit.plan
    prompt: Check the selected local feature and report blockers.
    send: false
---

Read .github/copilot-instructions.md, .specify/memory/constitution.md and docs/specs/compass.md. Use specs/001-queue-summary for this pilot. Keep project-specific instructions local. Do not grant permissions, modify .walk or approve decisions.

Resolve ambiguity in the Clarifications section of spec.md. Mark unresolved items [NEEDS CLARIFICATION]. A critical question needs a decision report first.
