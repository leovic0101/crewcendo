# Walk · ForgeMind release requirements

| ID | SHALL requirement | Verification |
|---|---|---|
| S01 | Recheck the existing 2.1.2 policy, workspace, inputs and local model before each advisory generation. Deny a forbidden route without retry. | test_guard.py and Verify Compass safeguards |
| S02 | Route one goal. Require Probe first without other opinions. Preserve original replies, limits and unresolved issues. | audit.py and manual review |
| S03 | Fill all four ForgeMind templates with pinned sources, partial traceability, independent tests and human review. Keep model suggestions separate from executable work. | test.py and regression.py |
| S04 | Create an owner-private package with a decision page, evidence and file fingerprints. Do not overwrite a prior draft or change the project. | audit.py and operator replay |
| V01 | Independently derive required IDs from the project task header and evaluate a candidate against the original review. | Verification controls |
| V02 | Block unsupported changes and allow at most one deterministic repair of an omitted task trace in a fresh copy. | Missing, duplicated, extra and multiple-row cases |
| V03 | Recheck the corrected candidate against the original and preserve remaining review objections and human authority. | Compare before and after hashes and read the decision |
