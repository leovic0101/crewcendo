## Walk 2.1.7 · Independent controller candidate

[Walk Guard operator guide](walk-2.1.7-dispatch.md) · [Validation and limitations](../validation/VAL-0021_2026-12-27_walk-217-dispatch_v01.html)

For synthetic ForgeMind M0-03 use Local → Ask → @walkguard. The independent path reached review after three successful stop tests. The native route below stays suspended. The owner decision remains pending. Walk 2.1.6 is the accepted local release.

# Walk 2.1.7 · Native coordination suspended

The owner accepted the three-agent demonstration on 27 December 2026. [VAL-0019](../validation/VAL-0019_2026-12-27_walk-217-native_v01.html) remains the historical record. [VAL-0020](../validation/VAL-0020_2026-12-27_walk-217-hook-failures_v01.html) supersedes its instructions. Do not restore the pilot, resume earlier native sessions or run the original decision command. It checks the old profiles, which have been withdrawn. No repeat approval is required.

1. Open ForgeMind.code-workspace and start a fresh chat. The Copilot agent picker should no longer offer fm217-compass. The ordinary Compass role is a separate profile outside the guarded workflow.
2. For controlled work choose Terminal → Run Task → Walk 2.1.2 - Verify Compass safeguards. Check six denials, zero workers for each denied route, blocked retries and a successful simulated control.
3. Use Walk 2.1.2 - Ask Compass (guarded) for supervised local planning. Keep final decisions with the operator. The local workflow does not use native Copilot subagents.
4. To validate the hold on this Mac run `/usr/bin/python3 -I -B test_hold.py -v` from a reviewed internal copy of [the hold tests](../../behavioral-tests/walk-2.1.7-hold). They check the archived pilot, original journal, timeout record, disabled installer, local control evidence and unchanged decision ledger. The previous native tests need the retired live profiles and are historical only.

Release requires a fresh healthy native route and zero starts when authorization fails, including interruption during a session. Neither a model refusal nor an empty hook journal proves this. Inspect native child sessions independently. See the validation report for the challenge and repeat steps.
