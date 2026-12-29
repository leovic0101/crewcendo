# Shared Copilot · Walk 2.1.7

**Accepted and released locally · 28 December 2026 · Build 2.1.728**

[Start ForgeMind](docs/GDE-0003_2026-12-28_walk-2.1.7-forgemind-start_v01.html) · [User manual and interactive handoffs](docs/MAN-0004_2026-12-28_walk-2.1.7-user-manual_v01.html) · [Operator guide](docs/specs/walk-2.1.7-copilot.md) · [Decision](docs/decisions/DEC-0011_2026-12-28_walk-217-release_v01.html) · [Validation](docs/validation/VAL-0023_2026-12-28_walk-217-remediation_v01.html) · [Release manifest](docs/validation/Walk-2.1.7-release.json)

**Walk 2.1.8 candidate · Hold** · ForgeMind M0-02 · Work `8c0b1883c34c4c7fb07f5dbdd00217b5`. No live decision recorded at validation. Open the current review before starting any new work. [Guide](docs/specs/walk-2.1.8.md) · [Replay the review](docs/validation/VAL-0024_2026-12-28_walk-218-forgemind_v02.html)

Open ForgeMind.code-workspace and run ForgeMind Verify. For development, select Compass in a fresh Copilot Chat and plan M0-02 with the first prompt in the guide. Picker handoffs are manual. For the fixed supervised exercise, use Local → Ask → `@walkteam M0-03`. Inspect the existing review before another exercise or checks. Release acceptance leaves work decisions untouched.

Native delegation remains suspended. Run is paused. The local 2.1.6 tasks use m6 with separate history. Earlier records below describe the releases at the time.

## Previous local workflow · Walk 2.1.6

**Accepted and released locally for supervised ForgeMind use · 27 December 2026**

[Quick start](docs/GDE-0002_2026-12-27_walk-2.1.6-quick-start_v01.html) · [User manual](docs/MAN-0003_2026-12-27_walk-2.1.6-user-manual_v01.html) · [Interactive architecture and agent workflow](docs/ARC-0001_2026-12-27_walk-2.1.6-agent-workflow_v01.html)

Open ForgeMind.code-workspace → Terminal → Run Task → **Walk 2.1.6 - Open work dashboard**. Check the latest draft before starting another. For a new goal, start local Ollama with GPT-OSS 20B and choose **Walk 2.1.6 - Compass workflow** from Shared Copilot. Only the owner decides on eligible work. Release acceptance creates no draft receipt.

[Operator steps](docs/specs/walk-2.1.6.md) · [Validation](docs/validation/VAL-0017_2026-12-27_walk-216-compass_v01.html) · [Owner acceptance](docs/decisions/DEC-0010_2026-12-27_walk-216-release_v01.html) · [Release manifest](docs/validation/Walk-2.1.6-release.json)

## Historical pilots before the independent Copilot release



[Walk Guard](docs/specs/walk-2.1.7-dispatch.md) · [Controller validation](docs/validation/VAL-0021_2026-12-27_walk-217-dispatch_v01.html) · [Native pilot decision](docs/decisions/DEC-0009_2026-12-27_walk-217-native-pilot_v01.html) · [Hook failure evidence](docs/validation/VAL-0020_2026-12-27_walk-217-hook-failures_v01.html) · [Chat adapter](docs/specs/walk-2.1.7.md)

Native delegation stays suspended after missing and timed-out hooks allowed workers to start. The four pilot profiles were withdrawn. Neither @compass nor @walkguard is the 2.1.6 entry point. Run remains paused.

## Previous release · Walk 2.1.5

[Quick start](docs/GDE-0001_2026-12-27_walk-2.1.5-quick-start_v01.html) · [User manual](docs/MAN-0002_2026-12-27_walk-2.1.5-user-manual_v01.html) · [Release decision](docs/decisions/DEC-0008_2026-12-27_walk-215-release_v01.html) · [Release manifest](docs/validation/Walk-2.1.5-release.json)

For the earlier dashboard, open ForgeMind.code-workspace → Terminal → Run Task → Walk 2.1.5 - Open dashboard. See [current status](docs/CONTINUE.md). Run remains paused.

# Shared Copilot · Crawl 1.1

[Start the local review](crawl/README.md) · [Specification](crawl/specs/001-crawl/spec.md) · [Specialist roles](crawl/roles.md)

Open shared-copilot.code-workspace. Use Tasks → Run Test Task for the offline gate, or Tasks → Run Task → Crawl for the operator workflow. No GitHub login is needed for Crawl. The separate live behavioral runner uses model credits. Select shared-copilot to test this project.

# Shared Copilot team

Open [shared-copilot.code-workspace](shared-copilot.code-workspace) in VS Code. This workspace contains only this directory. Edit roles in [agents](agents/), cases in [projects](behavioral-tests/projects/) and scoring criteria in [suite.json](behavioral-tests/suite.json).

The default test task checks the team and both offline suites. Use **Tasks → Run Task → Behavioral Tests** for previews and live runs by role, project, single case or matrix. Only live tasks use Copilot credits. Review results under behavioral-tests/runs/. The offline self-test uses disposable fixtures and needs no project checkout. Previews and live runs read the selected profiles’ project files from disk without opening their workspaces.

Edit the ten files in agents/ once for both projects. Keep this directory free of customer information, stack assumptions and project-specific tools. Keep repository rules in .github/copilot-instructions.md, and .github/role-guides/<role>.md. Spec Kit workflows remain local. VS Code loads agents through chat.agentFilesLocations relative to each workspace root. New projects can use the same setting. Do not also install these roles globally.

After edits reload trusted VS Code windows and inspect the agent picker. Verify one entry per name and matching project guidance. Workspace Trust remains under operator control. If the volume is offline the shared team is unavailable.

In the original installation, the optional adjacent rollback ZIP contains only the changed project files as they existed before migration. Restore the relevant project subtree over its original root after reviewing any subsequent changes. Remove the newly created Juriscope role-guides files only if no later edits depend on them.

## New project convention

1. Configure the shared agents folder once in the workspace. Do not copy agent definitions.
2. Keep common project rules in `.github/copilot-instructions.md`. Link the project charter there if required.
3. Create `.github/role-guides/<role>.md` for each role needing local context. Use lowercase filenames. Start from `templates/role-guide.md`. Keep local workflows and tools in the project.
4. Verify that handoffs resolve only to installed roles. Confirm the same role reads the appropriate project guide in each workspace.

## Behavioral regression testing

See [the runner guide](behavioral-tests/README.md) for offline checks, live role tests and project onboarding. Preview from this directory with `python3 behavioral-tests/run.py plan --changed`. Live runs use Copilot credits.
