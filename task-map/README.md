# Team Task Maps

Open [Crewcendo](../docs/task-map.html), [ForgeMind](../../forgemind/docs/task-map.html) or [Juriscope](../../juriscope/juriscope/docs/task-map.html) locally. Select a feature, then choose **Dependency map**. Hover or focus a card. Select it for evidence and next actions. Arrows point toward dependent work. Search by feature first, then by task. IDs repeat across features. Reload an open browser page after a handoff. Copies are static and can contain internal notes.

## Every handoff

1. Each specialist sends the task ID, finished work, safe evidence reference, gaps and next owner. Keep independent findings separate until submitted. Compass reconciles them. An authorized coordinator records the handoff before closing it, following [the team instructions](team.instructions.md). Use one JSON object per line in specs/&lt;feature&gt;/handoffs.jsonl. Never write to restricted scopes.
2. In a trusted local workspace the extension rebuilds on startup and saved task, plan or handoff changes. It reads saved records only. A conversation, a model response or a button click alone cannot supply evidence. If an agent cannot record the handoff, report the pending update and route it to the coordinator.
3. Confirm the new entry under **Work recorded**. Probe checks the outgoing links and evidence. Scribe maintains readable names. Return the page link and ID. A task checkbox, table result or handoff cannot accept a release. Holds remain protected. Keep decision evidence separate.
4. On a warning, inspect **Output → Team Task Maps**, correct the record and use **Team Task Maps: Refresh registered projects**. Invalid data leaves the last valid page intact. Reopen VS Code if a newly installed extension has not activated. No change to workspace trust is required by this installation. Restricted windows do not run the extension.

## Record format

The standard reader supports specs/*/tasks.md with Spec Kit task IDs, explicit local dependencies, D-numbered gate notes, shared work packages and historical verification tables. For new work use a stable ID and one task per line.

```markdown
## Phase 1
- [ ] T001 Define the acceptance example [Depends: None]
  - **Owner:** Atlas
- [ ] T002 Implement the example [Depends: T001]
  - **Owner:** Forge
```

Use unique IDs within a feature. Line identifiers such as L8 are temporary display references. Give a new task a stable ID before using a handoff journal. No edges are guessed from prose or from phase order. Links to external prerequisites stay in gate text. Historical status is a point-in-time report. Specification-only folders without task rows are excluded. A blocked or held record remains conservative until explicitly reconciled by an authorized owner. Keep private data out of task records. Do not use the journal as an approval mechanism.

## Verify and onboard

For a standard project, run these from the Crewcendo root on this Mac. Substitute the absolute local project path. Omit --check for a manual refresh. ForgeMind retains its specialized map, M0-02 hold and Verify command. From ForgeMind run `python3 tools/task_map.py --check`.

```sh
/usr/bin/python3 -IB task-map/render.py /path/to/project --check
/usr/bin/python3 -IB task-map/test_map.py
node task-map/test_watch.cjs
```

For another project with local specs, check its task format and confirm docs/task-map.html is available for generated content. Install team.instructions.md as .github/instructions/task-map.instructions.md without overwriting local guidance. Run the renderer and inspect coverage before enrollment. The extension accepts only explicitly bundled local roots. Build with all desired roots, including the new one, after reviewing the sources and the ForgeMind adapter. Increase the package version on updates. Omit --forge if ForgeMind is absent.

```sh
/usr/bin/python3 -IB task-map/build.py /tmp/team-task-map.vsix "$PWD" "$PWD/../juriscope/juriscope" /path/to/project --forge "$PWD/../forgemind"
"/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code" --install-extension /tmp/team-task-map.vsix
```

The extension uses bundled code and the system Python in isolated mode. It never runs workspace scripts or asks for network access. Review and rebuild it when renderer code changes. To stop automatic updates disable **Crewcendo · Team Task Maps** in Extensions. Manual refresh and the last saved reports remain available.


## Product-owner views

For standard projects with specs/product-plan.json use `python3 -IB task-map/product.py "/project" --with-tasks`. Add `--check` to check freshness without writing. The new standard watcher uses the same command. Existing special adapters stay separate. The two generated views contain the same embedded data and work independently offline. See docs/project-documentation.html for onboarding and evidence requirements.
