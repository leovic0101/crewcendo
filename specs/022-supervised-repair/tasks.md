# Walk 2.1.12
## Supervised repair
- [x] T001 Define the M0-04 scope and enforce routing and access limits [Depends: None]
  - **Owner:** Codex
  - **Evidence:** R1, R2. test_flow.py and test_host.cjs
- [x] T002 Run a single supervised request with independent verification and review [Depends: T001]
  - **Owner:** Compass
  - **Evidence:** R1, R2. Run 736c1e4cb735, Probe, Forge, Lens, Atlas and Sentinel.
- [x] T003 Audit handoffs, integrate the candidate and verify both controls in a browser [Depends: T002]
  - **Owner:** Codex
  - **Evidence:** R3, R4. VAL-0029, ten receipts, 131 tests, 14 browser controls.
- [x] T004 Decide on supervised repair with retained animation and both regression guards [Depends: T003]
  - **Owner:** Human owner
  - **Evidence:** DEC-0016. Accepted 30 December 2026. M0-04 stays open for citation coverage.
