# Work packages
Format: ID | owner | prerequisites | requirement | effort points | evidence gate | outcome
- [ ] T001 | Scout | - | FR-001 | 1 | research | Identify the authoritative role list
- [ ] T002 | Bastion | - | FR-004 | 1 | boundary | Define failure behavior
- [ ] T003 | Lens | - | FR-003 | 1 | display | Define minimum disclosure
- [ ] T004 | Atlas | T001,T002,T003 | FR-001 | 2 | design | Reconcile aggregation and trust boundaries
- [ ] T005 | Forge | T004 | FR-002 | 2 | implementation | Implement the queue summary
- [ ] T006 | Probe | T005 | FR-002 | 2 | tests | Verify all four requirements
- [ ] T007 | Sentinel | T006 | FR-004 | 1 | review | Check risk evidence independently
- [ ] T008 | Scribe | T007 | FR-003 | 1 | guide | Document operation and recovery
- [ ] T009 | Anchor | T008 | FR-004 | 2 | regression | Verify both offline suites and recovery
