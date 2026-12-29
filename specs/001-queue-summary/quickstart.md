# Operator check
Run python3 -I -B walk/conductor.py integrity and note the head. Run python3 -I -B walk/summary.py. Check ten role rows, the sum and the absence of identifiers. Rerun integrity and compare the head while no writers are active. A mismatch means stop and investigate. For recovery follow docs/specs/walk.md. Never reset live state to run this test.
