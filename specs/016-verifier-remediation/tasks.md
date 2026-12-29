# Validation map · ForgeMind M0-03
- [x] 1–2 and 6 · MatrixAgreement in ForgeMind test_verify.py and replay.py. Before 722 corrections, 93 malformed and 124 misplaced examples escaped detection. Two more underline styles produced 62 failures. The intermediate 723 build also rejected three valid Markdown fixtures. Nine methods now pass.
- [x] 3 · Run build.py verify and build.py verify local. Preserve earlier records and pin new inputs. Check both runtimes with 80 guard and 11 workflow tests each. The local Ollama path received offline tests only.
- [x] 4 · Run test_chat.py, test_model.cjs and test_dispatch.py alongside @walkteam checks. Inspect the ForgeMind run journal and compare agent requests to the plan.
- [x] 6–7 · Check 155 nested heading and continuation cases, 31 separators with and without fences, and four valid thematic breaks. Reproduce the held runs with replay.py.
- [x] 5 · audit.py blocked changed evidence and repeat submission. The disposable receipt persisted. Live database integrity passed with zero decisions. Work a192c65ad6464585abc7c893fb318f2c is ready for the owner.
- [ ] Owner reviews the eligible draft. Keep milestone authorization separate from the work receipt.
- [x] Follow-up · supplemental.py verified exact case errors and matching escaped pipes on all 31 rows without changing the frozen package.

- [x] Owner formally accepted Walk 2.1.7 on 28 December 2026. Local release 2.1.728 recorded in DEC-0011. The separate draft remains undecided at release.
