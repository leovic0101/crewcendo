# Shared Copilot · Walk 2.1.7

**Accepted and released locally · 28 December 2026 · Build 2.1.728**

[Start ForgeMind](GDE-0003_2026-12-28_walk-2.1.7-forgemind-start_v01.html) · [User manual and interactive handoffs](MAN-0004_2026-12-28_walk-2.1.7-user-manual_v01.html) · [Operator guide](specs/walk-2.1.7-copilot.md) · [Decision](decisions/DEC-0011_2026-12-28_walk-217-release_v01.html) · [Validation](validation/VAL-0023_2026-12-28_walk-217-remediation_v01.html) · [Release manifest](validation/Walk-2.1.7-release.json)

**Walk 2.1.8 candidate · Hold** · ForgeMind M0-02 · Work `8c0b1883c34c4c7fb07f5dbdd00217b5`. No live decision recorded at validation. Open the current review before starting any new work. [Guide](specs/walk-2.1.8.md) · [Replay the review](validation/VAL-0024_2026-12-28_walk-218-forgemind_v02.html)

Open ForgeMind.code-workspace and run ForgeMind Verify. For development, select Compass in a fresh Copilot Chat and plan M0-02 with the first prompt in the guide. Picker handoffs are manual. For the fixed supervised exercise, use Local → Ask → `@walkteam M0-03`. Inspect the existing review before another exercise or checks. Release acceptance leaves work decisions untouched.

Native delegation remains suspended. Run is paused. The local 2.1.6 tasks use m6 with separate history. Earlier records below describe the releases at the time.

## Previous local workflow · Walk 2.1.6

**Accepted and released locally for supervised ForgeMind use · 27 December 2026**

[Quick start](GDE-0002_2026-12-27_walk-2.1.6-quick-start_v01.html) · [User manual](MAN-0003_2026-12-27_walk-2.1.6-user-manual_v01.html) · [Interactive architecture and agent workflow](ARC-0001_2026-12-27_walk-2.1.6-agent-workflow_v01.html)

Open ForgeMind.code-workspace → Terminal → Run Task → **Walk 2.1.6 - Open work dashboard**. Check the latest draft before starting another. For a new goal, start local Ollama with GPT-OSS 20B and choose **Walk 2.1.6 - Compass workflow** from Shared Copilot. Only the owner decides on eligible work. Release acceptance creates no draft receipt.

[Operator steps](specs/walk-2.1.6.md) · [Validation](validation/VAL-0017_2026-12-27_walk-216-compass_v01.html) · [Owner acceptance](decisions/DEC-0010_2026-12-27_walk-216-release_v01.html) · [Release manifest](validation/Walk-2.1.6-release.json)

## Historical pilots before the independent Copilot release



[Walk Guard](specs/walk-2.1.7-dispatch.md) · [Controller validation](validation/VAL-0021_2026-12-27_walk-217-dispatch_v01.html) · [Native pilot decision](decisions/DEC-0009_2026-12-27_walk-217-native-pilot_v01.html) · [Hook failure evidence](validation/VAL-0020_2026-12-27_walk-217-hook-failures_v01.html) · [Chat adapter](specs/walk-2.1.7.md)

Native delegation stays suspended after missing and timed-out hooks allowed workers to start. The four pilot profiles were withdrawn. Neither @compass nor @walkguard is the 2.1.6 entry point. Run remains paused.

## Previous release · Walk 2.1.5

[Quick start](GDE-0001_2026-12-27_walk-2.1.5-quick-start_v01.html) · [User manual](MAN-0002_2026-12-27_walk-2.1.5-user-manual_v01.html) · [Release decision](decisions/DEC-0008_2026-12-27_walk-215-release_v01.html) · [Release manifest](validation/Walk-2.1.5-release.json)

[Current handoff](CONTINUE.md). The 2.0.6 instructions below are historical.

# Continuing Walk 2.0.6

Open Walk-Continue.code-workspace from the internal Walk-Local-2.0.6 installation in Documents/Codex. Open a new Copilot chat and type /resume-walk, or give your chosen assistant the generated handoff Markdown and checkpoint. The handoff folder is an editable development copy. Keep NEXT.md up to date after changes outside the controller.

[Operator guide](specs/walk-2.0.6.md) | [Control center snapshot](validation/VAL-0005_2026-12-25_walk-control-center_v01.html) | [Review brief](decisions/DEC-0002_2026-12-25_walk-local-review_v01.html)

Only the human operator uses Walk-Control.code-workspace. An exported snapshot is context, never authorization. Keep all keys and private state on the original Mac.
