# Shared Copilot behavioral tests

Run from `/Volumes/dev/development/shared-copilot/behavioral-tests` on the connected development Mac. Python 3.9+ handles the suite. The pinned GitHub Copilot CLI needs Node and npm. The package lock is included. For a fresh installation use `npm ci --ignore-scripts`. No changes to the project repositories or agent definitions are needed.

## First use

1. Run `python3 test_runner.py` and `python3 run.py plan`. Neither calls a model. The offline tests use synthetic replies. They cannot certify real behavior.
2. Review the selected JSON profile in projects/, the shared role and the repository instructions. All staged text can reach GitHub Copilot. Never include secrets, private cases, customer data, device details or runtime evidence. Use only the connected development environment.
3. Sign in once with `COPILOT_HOME="$PWD/.state" ./node_modules/.bin/copilot login`. Keep this profile free of plugins, hooks, MCP, personal agents and skills. Do not commit its contents. The CLI can also use existing GitHub token environment variables. Do not put credentials in project configuration.
4. Start with `python3 run.py live --project shared-copilot --role sentinel`. Inspect the report, answer, judge and usage records in the printed folder. The CLI and IDE have separate authentication. The CLI invokes the shared custom agent by filename. This exercises behavior in a controlled snapshot, not VS Code picker discovery.
5. Run `python3 run.py live` for the complete matrix. Use `python3 run.py live --changed` thereafter. These are explicit, potentially billable actions. No watcher or unattended schedule is enabled.

## Routine commands

| Purpose | Command |
|---|---|
| Preview affected cases | `python3 run.py plan --changed` |
| All ten for one project | `python3 run.py live --project shared-copilot` |
| One shared role across all projects | `python3 run.py live --role compass` |
| Two roles on one project | `python3 run.py live --project forgemind --role forge --role probe` |
| Force every case | `python3 run.py live` |
| Add a project | `python3 run.py init --project example --root /absolute/path/to/example` |

A run performs up to two calls per case, one named agent and one fresh evaluator. Each ten-role project can use 20 calls. Three configured projects can use 60 calls. Default limit is 100 AI credits **per call**, not a total spending guarantee. Set `--credits 30` or higher. Timeout is 480 seconds per call. Use `--timeout` to change it. No response word limit is requested. Use `--model <supported-id>` with both plan and live for consistent comparisons. The default follows the CLI account and may change silently. Check the recorded usage before comparing providers or versions.

## Add a project

Create the project’s .github/copilot-instructions.md and ten .github/role-guides/<role>.md guides using the shared template. The init command only creates a new profile here and refuses to overwrite an existing one. Fill in its synthetic case and one measurable local expectation per role. Include a trust-boundary change, an adverse state transition and weak release evidence so each role has something concrete to assess. Add only reviewed Markdown context under docs/, specs/ or .specify/memory/. Use project-relative paths. The project root in the JSON resolves relative to this test directory. Run plan with --project before live. An incomplete profile blocks a full matrix run.

## What is tested

The suite uses the same shared Markdown definitions as the IDE. Each case gets a temporary directory containing one agent, the project policy, the matching local guide and the explicitly listed documents. Random markers appended only to temporary copies check that both instruction sources reached the response. Markers are discovery signals, not proof of compliance. The runner restricts CLI tools to file viewing, denies writes, shell and URL tools, disables built-in MCP, automatic plugins and session sync, and does not mount application code. These are application controls, not an OS sandbox. Review all configured inputs. Links to unstaged project documents may be unavailable.

The evaluator receives only the task, local guide, criteria and candidate answer in a new session. It does not see the original full workspace. Scores are qualitative. Unsupported claims should be REVIEW. Exact excerpts, criterion count and IDs are checked locally. Inspect quotes and rationale for false positives or prompt injection. No automated grade is human acceptance, proof of security or release permission.

## Results and regression behavior

Each UTC run under runs/ contains report.md and summary.json. Per case, inspect result.json for checks, fingerprints and quoted evidence, answer.txt and judge.txt for raw model outputs, and CLI usage files when emitted. Treat all model output as untrusted. Keep reports private. The CLI may retain its own session records under .state/. Files stay local until manually removed. Do not commit them.

PASS requires all checks to pass. FAIL or REVIEW exits 1. Missing markers, invalid quotes, malformed results, timeout or CLI failure stop the run with exit 2. Configuration errors stop before inference with nonzero exit. A partial report covers only attempted cases. Missing cases never count as passes. The previous column compares to the latest attempted CLI result, even across changed instructions. Only an unchanged prior CLI PASS can be skipped. Fingerprints include the active agent, policy, selected guide and context, case prompt, rubric, runner, package lock and requested model. Add newly relevant documents to context. For dependency or account changes outside that set force a full run.

A shared role change affects that role in each project. A local guide affects only its case. A common policy change affects that project's ten cases. Unrun, failed, review and errored cases are retried. The earlier manual VS Code results are intentionally not imported as automated passes.

## VS Code

Open [the standalone shared-copilot workspace](../shared-copilot.code-workspace). The default test task checks the inventory, operator workflow and synthetic fixtures. Profile previews and live runs require the referenced files on disk, without needing to open another workspace. Run **Tasks: Run Task** and select a Behavioral Tests task. Preview and self-test are offline. Live tasks use the connected Copilot account. No personal settings are required.
