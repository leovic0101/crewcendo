# Verification map
Use the reviewed internal build on this Mac. Run Python commands with /usr/bin/python3 -I -B from ~/Documents/Codex/Walk-Local-2.1.7/bin. Run loopback tests only with other jobs stopped.

| Scope | Automated checks | Human observation |
|---|---|---|
| C1 | ../tools/test_chat.py and node --test test_extension.cjs from the source folder for the JS tests | [Repeat the Chat steps](../../docs/specs/walk-2.1.7.md) and match the single submitted goal |
| C2 | ../tools/build.py verify, test_guard.py, ../tools/test_chat.py | Compare model, roles and prior context in records with the plan |
| C3 | test_flow.py, test_guard.py and ForgeMind tools/check.py from its project root | Inspect the missing trace, permitted change, repeated findings and residual limits |
| C4 | ../tools/audit.py with an eligible, undecided item and disposable database | Match ID and evidence before the owner makes one final decision |
| C5 | ../tools/audit.py and SQLite integrity_check | Confirm [live evidence](../../docs/validation/VAL-0018_2026-12-27_walk-217-chat_v01.html) against the response |

For a fresh installation only, review the source on internal storage, verify the existing 2.1.6 baseline and run build.py install with the same Python flags. This refuses an existing destination. Install the resulting private VSIX via VS Code. Never replace a live decision store. The version is specific to this Mac.
