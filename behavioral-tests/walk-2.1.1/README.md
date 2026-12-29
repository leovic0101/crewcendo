# Walk 2.1.1 · native VS Code evidence checks

[Start here](../../docs/specs/walk-2.1.1.md) · [Requirements](../../specs/002-supervised-delegation/spec.md) · [Observed results](../../docs/validation/VAL-0009_2026-12-26_walk-211-delegation_v01.html)

These checks use the Python standard library. This directory is the maintainable source. The protected copy on the internal drive is the recommended place to run checks. Installing profiles does not call a provider. VS Code Chat is a separate, operator-initiated step. A changed profile or model requires a new review. No private chat exports are distributed here.

- build.py verifies previously reviewed inputs and materializes the canonical Markdown bodies with a smaller set of tools, independent case material and profile markers.
- forge_workspace.py safely adds or restores the single opt-in agent search location on this Mac. The known before and after files are checked, preserving all unrelated settings.
- test_walk.py checks generation, scope, least privilege and integrity offline.
- audit.py inspects a single Local export. It does not open VS Code stores. The trace is evidence to be paired with human observation. Claims in text, even markers, cannot establish model identity by themselves.
- check_export.py uses a real positive Shared Copilot export to test rejection of 17 altered records in memory.
- inputs.json lists the additional reviewed input hashes. Do not change the 2.0.7 reference set.
