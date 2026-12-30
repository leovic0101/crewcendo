# Walk 2.1.10
## Supervised remediation
- [x] T001 Constrain dispatch, evidence collection and allowed edits [Depends: None]
  - **Owner:** Codex
  - **Evidence:** D01–D03, test_host.cjs and test_2110.py
- [x] T002 Select the team, collect independent analysis, select the patch and review the result [Depends: T001]
  - **Owner:** Compass
  - **Evidence:** D02–D04, run 54425f2df943 with Probe, Forge and Sentinel. Six verified transfers.
- [x] T003 Verify candidate and applied working files, preserve the record and document follow-up [Depends: T002]
  - **Owner:** Codex
  - **Evidence:** D03–D05, VAL-0027. 129 checks passed. M0-04 remains open.
- [x] T004 Decide whether to accept bounded supervised coordination and tracking for build 2.1.1003 [Depends: T003]
  - **Owner:** Human owner
  - **Evidence:** DEC-0014 · Owner accepted supervised dynamic orchestration and automatic handoff tracking on 30 December 2026. M0-04 stays open for verification.
