# Tasks and traceability

| Work | Requirement | Evidence on this Mac |
|---|---|---|
| Switch the ForgeMind entry point and pin the installation | G01 | build.py, preflight, controller tests, VS Code startup with an extra read tool blocked |
| Restrict model input and output | G02 | guard.py request_body and read_answer, fixed loopback client, no registered tools, response and model tests |
| Validate all recipients before dispatch | G03 | route, full-plan fixture, VS Code live self-delegation denial |
| Close denied sessions and reject any second attempt | G04 | Session, exclusive run files and directory lock, five paired rejection and retry controls, trace mutation tests |
| Run real ForgeMind goals and protect the owner | G05 | M0-01 stopped without generation. M0-02 and M0-03 returned to review. Matching handoff fingerprints. Independent review quality remains insufficient |
| Verify prior files, release and evidence | G06 | 39 controller tests, 12 audit tests, 53 ForgeMind development tests, 56 / 14 / 34 earlier protected files compared |
| Human acceptance | G05, G06 | Pending. No approval writer or automatic progression |

[Observed results](../../docs/validation/VAL-0011_2026-12-26_walk-212-guard_v01.html) · [Manual verification](../../docs/specs/walk-2.1.2-guard.md)
