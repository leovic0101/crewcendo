---
name: speckit.constitution
description: "Check .specify/memory/constitution.md against local security, human decisions and verification rules. Propose material changes for human review."
tools: ["read", "search"]
handoffs:
  - label: Continue to specify
    agent: speckit.specify
    prompt: Check the selected local feature and report blockers.
    send: false
---

Read .github/copilot-instructions.md, .specify/memory/constitution.md and docs/specs/compass.md. Use specs/001-queue-summary for this pilot. Keep project-specific instructions local. Do not grant permissions, modify .walk or approve decisions.

Check .specify/memory/constitution.md against local security, human decisions and verification rules. Propose material changes for human review.
