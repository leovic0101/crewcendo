# Walk 2.1.4 · ForgeMind Verify source repair

M0-03 · VER-01, VER-02 · AT-29 partial. Development only.

1. R1 The controller SHALL verify the reviewed release, project inputs and local model before each isolated role request. No external tools, retry loops, changes to permissions or device access.
2. R2 Probe SHALL receive only its role, relevant specification, unmodified implementation and input formats. Record the exact request. Require a passing control and a failing negative assertion on a disposable fixture before dispatch to Forge.
3. R3 Forge SHALL submit one bounded replacement for matrix only. No generated code may execute directly. Review the diff and pin the exact candidate before testing it in a separate development copy. Preserve originals.
4. R4 Run the same regression and full development checks. Sentinel SHALL receive before and after source and test evidence. Withhold disputed changes. Require human review before promotion. No product acceptance or printer authority.
