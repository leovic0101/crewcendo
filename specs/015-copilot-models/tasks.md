# Verification map · candidate 2.1.722

- [x] P1 — Verify model and project identity in VS Code. Run test_chat.py and test_model.cjs. Inspect provider and request count in the live journal.
- [x] P2 — Verify the three fault journals, one-use grants and permitted role sequence with test_dispatch.py and held.py.
- [x] P3 — Inspect fixed input and no-tools boundary. Test the bridge with simulated tool calls and unexpected providers. Compare installed files against the VSIX.
- [x] P4 — Inspect the live HOLD and denied decision path in held.py. Exercise the positive decision path only in test_flow's disposable database.
- [ ] Resolve both Sentinel findings through separate ForgeMind change control. Revalidate the baseline, eligible path, and single owner gate before release. No acceptance inferred.
