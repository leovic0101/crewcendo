# Walk decision register

[DEC-0001 · Local decision history · v01](DEC-0001_2026-12-25_walk-decision-history_v01.html) · [Operating guide](../specs/walk.md)

[DEC-0002 · Walk 2.0.6 local pilot review · v01](DEC-0002_2026-12-25_walk-local-review_v01.html) · [VAL-0005 · Control center snapshot](../validation/VAL-0005_2026-12-25_walk-control-center_v01.html)

This is a read-only snapshot. Use the internal Walk Control workspace for current status and the final decision. DEC-0002 belongs to the 2.0.6 controller. Do not import its report into the legacy SQLite workflow.

Use one register per project. Publish each immutable brief under docs/decisions/ as DEC-NNNN_YYYY-MM-DD_short-topic_vNN.html. Sort by ID. Increment the revision for changed evidence, scope, options or recommendation. Preserve earlier pages. Check current state in Conductor, since a copied report is only a snapshot.

For a new brief copy walk/brief.json to walk/DEC-0004.json, edit the fields and append that path to prepare, review and status. Add a relative link here. Use local dates and consecutive revisions starting at 1. Include sanitized facts only. Never put tokens, sensitive records or private machine details in a report.

DEC-0001 selected B, embedded SQLite, for local use. See the [recovery procedure](../specs/walk.md). On a fresh installation the example is unselected. Only the installed history carries the original decision.


[DEC-0003 · Final Walk pilot review](DEC-0003_2026-12-25_walk-local-review_v01.html) · [VAL-0006 · Security and verification dashboard](../validation/VAL-0006_2026-12-25_walk-hardening_v01.html) · [Operating guide](../specs/walk-2.0.7.md)

Review snapshots are advisory. Use the internal 2.0.7 controller for the single final decision. Never run the recovery archive directly from this volume. Verify its digest against the independent checksum before extracting to private internal storage.

[DEC-0004 - Walk 2.1.1 workspace trust](DEC-0004_2026-12-26_walk-211-workspace-trust_v01.html) - The owner chose trust for only the internal review workspace. [VAL-0009 - Observed agent calls](../validation/VAL-0009_2026-12-26_walk-211-delegation_v01.html). Workspace trust does not accept a release.

[DEC-0005 · Walk 2.1.2 and 2.1.3 owner acceptance](DEC-0005_2026-12-27_walk-212-213-acceptance_v01.html) · [Coordinated planning](../specs/walk-2.1.3.md) · 27 December 2026. Both decisions closed. Delivery evidence is recorded separately.

[DEC-0006 · 2.1.4 accepted](DEC-0006_2026-12-27_walk-214-acceptance_v01.html) · [DEC-0007 · 2.1.5 review snapshot](DEC-0007_2026-12-27_walk-215-dashboard_v01.html) · [2.1.5 operator instructions](../specs/walk-2.1.5.md). ForgeMind uses the 2.1.5 dashboard for this release.

[DEC-0008 · Walk 2.1.5 accepted and released locally](DEC-0008_2026-12-27_walk-215-release_v01.html) · [Manual](../MAN-0002_2026-12-27_walk-2.1.5-user-manual_v01.html). DEC-0007 remains the original validation snapshot.

[DEC-0009 · Walk 2.1.7 native pilot accepted](DEC-0009_2026-12-27_walk-217-native-pilot_v01.html) · [Release held after two native failures](../validation/VAL-0020_2026-12-27_walk-217-hook-failures_v01.html)

[DEC-0010 · Walk 2.1.6 accepted and released locally](DEC-0010_2026-12-27_walk-216-release_v01.html) · [Manual](../MAN-0003_2026-12-27_walk-2.1.6-user-manual_v01.html) · [Interactive workflow](../ARC-0001_2026-12-27_walk-2.1.6-agent-workflow_v01.html) · [Manifest](../validation/Walk-2.1.6-release.json). No work decision was recorded. Walk 2.1.7 was pending at that time.

[DEC-0011 · Walk 2.1.7 accepted and released locally](DEC-0011_2026-12-28_walk-217-release_v01.html) · [User manual](../MAN-0004_2026-12-28_walk-2.1.7-user-manual_v01.html) · [Validation](../validation/VAL-0023_2026-12-28_walk-217-remediation_v01.html) · 28 December 2026. Draft decisions remain separate.

[DEC-0012 · Walk 2.1.8 orchestration · Decision brief](DEC-0012_2026-12-28_walk-218-orchestration_v01.html) · [Release criteria](../../specs/017-compass-design/acceptance.md). ForgeMind M0-02 remains held.

[DEC-0012 v02 · Walk 2.1.8 released for supervised local orchestration](DEC-0012_2026-12-28_walk-218-orchestration_v02.html) · [Manual](../MAN-0005_2026-12-28_walk-2.1.8-user-manual_v01.html) · [Manifest](../validation/Walk-2.1.8-release.json). One owner approval on 28 December 2026. ForgeMind M0-02 remains on hold and inspection-only. Revision 01 is the historical brief.

[DEC-0013 · Walk 2.1.9 supervised orchestration and tracking](DEC-0013_2026-12-29_walk-219-release_v01.html) · [Manual](../MAN-0006_2026-12-29_walk-2.1.9-user-manual_v01.html)

[DEC-0014 · Walk 2.1.10 dynamic orchestration and tracking](DEC-0014_2026-12-30_walk-2110-release_v01.html) · [Manual](../MAN-0007_2026-12-30_walk-2.1.10-user-manual_v01.html)

[DEC-0015 · Walk 2.1.11 supervised task coordination](DEC-0015_2026-12-30_walk-2111-release_v01.html) · [Manual](../MAN-0008_2026-12-30_walk-2.1.11-user-manual_v01.html) · [Executive summary](../RPT-0002_2026-12-30_walk-2111-executive-summary_v01.html)

[DEC-0016 · Walk 2.1.12 supervised remediation](../decisions/DEC-0016_2026-12-30_walk-2112-release_v01.html) · [Manual](../MAN-0009_2026-12-30_walk-2.1.12-user-manual_v01.html) · [Evidence](../validation/VAL-0029_2026-12-30_walk-2112-m004_v01.html)

[DEC-0017 · Walk 2.1.13 supervised original code generation](../decisions/DEC-0017_2026-12-31_walk-2113-release_v01.html) · [Manual](../MAN-0010_2026-12-31_walk-2.1.13-user-manual_v01.html) · [Evidence](../validation/VAL-0030_2026-12-31_walk-2113-promptquest_v01.html)

[DEC-0019 · Walk 2.1.15 supervised verification](DEC-0019_2026-12-31_walk-2115-release_v01.html) · [Release checks](../validation/VAL-0035_2026-12-31_walk-2115-release_v01.html)

[DEC-0020 · Walk 2.1.16 supervised repair and retest](DEC-0020_2026-12-31_walk-2116-release_v01.html) · [Release checks](../validation/VAL-0037_2026-12-31_walk-2116-release_v01.html)

[DEC-0021 · Handoff Lens review](DEC-0021_2026-12-31_walk-2117-handoff-lens_v01.html) · [DEC-0022 · Walk 2.1.17 acceptance](DEC-0022_2026-12-31_walk-2117-release_v01.html) · [Release checks](../validation/VAL-0038_2026-12-31_walk-2117-release_v01.html)

[DEC-0023 · Handoff Lens review](DEC-0023_2026-12-31_walk-2118-forgemind_v01.html) · [DEC-0024 · Walk 2.1.18 acceptance](DEC-0024_2026-12-31_walk-2118-release_v01.html) · [Release checks](../validation/VAL-0039_2026-12-31_walk-2118-release_v01.html)
