# Walk 2.1.11
## One prompt for development tasks
- [x] T001 Define task eligibility, evidence boundaries and route policy [Depends: None]
  - **Owner:** Codex
  - **Evidence:** W1–W3, test_policy.py. Previous fixed policy failed new role and objective tests.
- [x] T002 Implement and test the VS Code participant, independent controller and review output [Depends: T001]
  - **Owner:** Codex
  - **Evidence:** W1–W5, test_flow.py, test_host.cjs. T29 simulated separately.
- [x] T003 Coordinate the live M0-04 verification from one objective [Depends: T002]
  - **Owner:** Compass
  - **Evidence:** W2–W5, run bb547e5771cb, Probe, Forge, Lens, Bastion and Sentinel.
- [x] T004 Audit the transfer evidence and reproduce findings on disposable pages [Depends: T003]
  - **Owner:** Codex
  - **Evidence:** W4–W5, VAL-0028, verify.py, motion.py and motion.cjs.
- [x] T005 Decide whether to accept supervised coordination for eligible ForgeMind development tasks [Depends: T004]
  - **Owner:** Human owner
  - **Evidence:** DEC-0015 · Accepted 30 December 2026 for supervised coordination and tracking. Both M0-04 findings remain open for remediation.
