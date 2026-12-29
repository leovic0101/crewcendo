# Sentinel review evidence • offline engineering assessment
Risk 1: A stale derived row could hide queued work. Replaying the journal and comparing the projection catches a mismatched state. Same-account replacement remains possible.
Risk 2: A summary that lists raw messages leaks task references. Restrict output to aggregate counts and compare the exact fields against the fixture.
Risk 3: Treating receipt as completion could bypass validation. Keep planning separate from inbox acknowledgments and gate execution on observed test results.
- Improvement 1: Probe should retain the corrupted-row regression in test_integrity. This exercises the projection boundary.
- Improvement 2: Forge should preserve the fixed output schema in test_privacy so new fields cannot silently leak.
- Improvement 3: Anchor should measure lock wait under realistic queue growth before enabling polling. BEGIN IMMEDIATE serializes concurrent writers.
These are documented checks and recommendations. There is no live independent model attestation.
