# Crewcendo · Migration guide

Pronounced **crew-SEN-doh** (/kruːˈsɛn.doʊ/). [Executive summary](executive-summary.html) · [Manual](crewcendo-manual.html) · [Logo files](brand/README.md)

The canonical repository is [leovic0101/crewcendo](https://github.com/leovic0101/crewcendo). Keep the local folder named `Crewcendo` with this capitalization. On a new development Mac clone to that explicit directory. Git history and version tags accompany the source. GitHub issues, settings and hosted release assets are separate from Git history.

- Open `/Volumes/dev/development/Crewcendo/Crewcendo.code-workspace` for role maintenance and tests.
- Open `/Volumes/dev/development/forgemind/ForgeMind.code-workspace` for ForgeMind. The shared roles come from `../Crewcendo/agents`.
- Open `/Volumes/dev/development/juriscope/juriscope/.vscode/juriscope.code-workspace` for Juriscope. Its shared roles come from `../../Crewcendo/agents`. The local Ash role and Spec Kit roles remain project-specific.
- Reload existing VS Code windows after the migration. Check the agent picker and Team Task Maps output. Do not trust the whole drive or expand permissions. Use `crewcendo` for the behavioral test profile.

## Operating boundaries

The installed Crewcendo Team build 2.1.1103 uses the same `@walkteam` command, restricted to ForgeMind's enrolled workspace. Team Task Maps 1.0.1 watches the three registered projects. Existing extension publisher IDs are retained to upgrade the same extensions. No cloud model is required for local checks. Ordinary role selection is available separately from supervised routing.

The recorded Walk 2.1.11 run belongs to build 2.1.1102. Use the verification command in the operator guide with the original local observations. Historical releases retain original paths, names, hashes and decisions. Check the matching Git tag for historical file checksums. Old Walk 2.1.5 and 2.1.6 dashboard tasks have stale project pins from before this move and must stay blocked. Use the current workflow. Never repoint a sealed approval to a new build.

The original GitHub repository remains under the owner's control. Local run evidence, credentials and model state remain private. This migration grants no deployment, printer access, acceptance or authority to close ForgeMind tasks.
