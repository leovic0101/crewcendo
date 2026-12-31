---
applyTo: "**"
---
# Shared team task map

At every task handoff, including blocked work, the outgoing role supplies the feature, stable task ID, work done, sanitized evidence reference or "unverified", next action and receiving role. Submit independent reviews before sharing findings. Compass or the authorized coordinator appends one JSON line to specs/<feature>/handoffs.jsonl beside tasks.md as part of the handoff. Create it if absent. Example for format only

```json
{"date":"2026-12-29","task":"T001","from":"Forge","to":"Probe","state":"progress","done":"Added fixture","evidence":"tests/example","next":"Verify independently"}
```

Use the actual date, task and evidence. Allowed states are progress, blocked and hold. Record full completion and dependencies only in the authorized backlog. Never change protected inputs, waive a hold, expose private data or grant approval. Never append directly as a read-only role. If recording is outside scope, return a proposed record to the coordinator and flag the map as pending.

The local Team Task Maps extension rebuilds docs/task-map.html from saved files. Before closing a handoff, Compass verifies the new record in the generated page or requests verification by an authorized role. Return the map link, feature, task and next owner. If unavailable or stale, say so explicitly. Probe checks affected dependencies and Scribe maintains clear titles. Keep any unresolved handoff visible until reconciled.

For projects with specs/product-plan.json, refresh and verify both product views after each handoff. Follow completion.instructions.md. Compass must not declare work done without a passing strict check.
