# Crewcendo Walk · Stable phase release

**1 January 2027 · walk-stable-2.1.18 · Build 2.1.1805**
Walk is complete for supervised delivery. Run is paused until further notice.

Open the [field guide](docs/Walk-stable.html) locally. Use the [full operator manual](docs/crewcendo-manual.html) for version-specific steps. Use [the original release decision](docs/decisions/DEC-0024_2026-12-31_walk-2118-release_v01.html) to check scope.

## Start a project

1. Open the target project’s own VS Code workspace. Keep project rules in its own .github/copilot-instructions.md and role guides. Verify that the shared agents directory resolves to the trusted Crewcendo checkout. Workspace trust is local to each project.
2. Choose one reversible task with synthetic inputs, acceptance examples and explicit exclusions. Start in read-only mode. Use the field guide’s prompt. Check which participant is active before asking for work.
3. Use Compass for planning and manual handoffs. Only a separately enrolled controller can coordinate agents automatically. The special ForgeMind transfer and PromptQuest build pilots are locked. Do not clear their locks.
4. Review saved handoffs, independent checks, remaining risks and the exact candidate. Accept once per candidate or return it for revision. Stop for material changes to trust, scope, cost, safety or external effects.

## Follow the work

[Executive summary](docs/executive-summary.html) · [Architecture](docs/architecture-and-design.html) · [Feature map](docs/feature-map.html) · [Roadmap](docs/roadmap.html) · [Task map](docs/task-map.html)

[Project templates](docs/project-documentation.html) · [Watcher and handoff format](task-map/README.md) · [Installation and recovery](docs/specs/walk-2.1.18.md) · [Paused work](docs/CONTINUE-RUN.md)

## Verify this edition

The [phase manifest](docs/validation/Walk-stable.json) lists changed files. From the repository root run `python3 -IB task-map/product.py . --with-tasks --check` and `python3 -IB templates/project-docs/documents.py check .`. Verify closure separately using `python3 -IB task-map/finish.py . MAP`, repeating with F9, F10, F11 and F12. Each must report verified. For historical delivery tests use the exact v2.1.18 input set at the enrolled paths on the original Mac. A newer plan correctly fails the historical checksum. Never change the expected hash to permit a replay.

Versioned decisions, signed-off content and historical checklists describe their original dates. Older unresolved pilot tasks and product decisions remain separate. PromptQuest family playtesting remains open. ForgeMind M0-02 remains inspection-only. Run trial reports are historical context. The separate local grader changes and reader candidates are excluded from this release.
