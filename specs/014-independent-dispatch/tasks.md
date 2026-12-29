# Verification map

[Operator procedure](../../docs/specs/walk-2.1.7-dispatch.md) · [Source and test files](../../behavioral-tests/walk-2.1.7-dispatch) · [Captured runs](../../behavioral-tests/walk-2.1.7-dispatch/results.json)

| Requirement | Evidence |
|---|---|
| D1 | test_chat.py and test_settings.cjs, workspace identity in extension.js, live Local Ask prompt |
| D2 | test_dispatch.py, independent process deadline, live VS Code fault command, one-use, changed input, expiry, unknown settings, replay and loss checks |
| D3 | Installed test_guard.py, test_flow.py, ForgeMind tools/check.py and healthy trace review |
| D4 | audit.py using a disposable database, displayed evidence, package drift and duplicate request denial |
| D5 | VAL-0021, results.json and reproduction procedure |

Use reviewed internal copies. From the private bin folder run each Python file with /usr/bin/python3 -I -B. The installed intake and audit tests are in ../tools. Run the supplied test_dispatch.py by its full path. It checks the saved fault journals too. Run node --test test_settings.cjs in the reviewed source folder. Run ForgeMind tools/check.py from its root. The tests need normal Mac process execution and loopback for the local form. audit.py requires the latest live item to be eligible and undecided. Never run the operator command as a test. evidence.py captures this exact four-run sequence only.
