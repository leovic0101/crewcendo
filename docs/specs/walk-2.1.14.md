# Walk 2.1.14 · Dependency maps and project documentation

Released 31 December 2026 · Build 2.1.1401 · Team Task Maps 1.0.3

The owner accepted MAP. The shared project template generates four feature diagrams from one product plan. The fifth page is a task diagram when a backlog exists. Read the [manual](../crewcendo-manual.html) and [project standard](../project-documentation.html).

## Reproduce the template check

1. Create an empty project folder. In Crewcendo.code-workspace run **Crewcendo · Create missing project documents** with that path.
2. Open each of the four HTML files offline. Confirm the same starter feature in each diagram. Replace the narrative draft fields and define milestones, features and prerequisites in specs/product-plan.json.
3. Save a backlog under specs/001-example/tasks.md and reference its tasks in the plan. Run **Crewcendo · Refresh product views**. Confirm the task map appears.
4. Save a handoff. For enrolled trusted standard workspaces the extension refreshes the files. Otherwise run the refresh task. Reopen the pages and compare plan revisions. Run **Crewcendo · Check project documents**.
5. Compass must reconcile missing evidence and stale views. Verify the tests, security review, validation and documentation before the owner decision. Check the exact accepted scope again after that decision.

## Release verification

From Crewcendo run `python3 -IB task-map/product.py . --with-tasks --check` and `python3 -IB task-map/finish.py . MAP`. The latter refreshes the documents and checks the decision. Use a writable checkout named Crewcendo. For the extension build and local registration see [task map setup](../../task-map/README.md).

The shared renderer, trust checks and supervision boundaries are unchanged from the reviewed candidate. Walk 2.1.13 remains the prior pilot. PromptQuest family playtesting remains open. Run remains paused. The next proposed verification capability requires a separate decision.
