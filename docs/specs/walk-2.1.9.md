# Walk 2.1.9 · Released 29 December 2026

[User manual](../MAN-0006_2026-12-29_walk-2.1.9-user-manual_v01.html) · [Owner decision](../decisions/DEC-0013_2026-12-29_walk-219-release_v01.html) · [Manifest](../validation/Walk-2.1.9-release.json)

[Read the validation and decision brief](../validation/VAL-0026_2026-12-29_walk-219-m004_v01.html) · [ForgeMind map](../../../forgemind/docs/task-map.html) · [Requirements](../../specs/019-map-handoffs/spec.md)

Build 2.1.902 is installed locally. Run 9eced73a163e is complete and locked, accepted for supervised orchestration and automatic handoff tracking only. Do not resubmit the prompt to inspect it. The ordinary Compass picker has manual handoffs. The validated participant is separate.

## Inspect the result

1. Open the map in a browser, search for M0-04 and select the task. Read the four dated transfers after its existing development note. Confirm the latest revision is 624df93f9406 for this run. Later work may change the current revision.
2. Open the decision brief. Expand each transfer and the five advisory replies. Compare the two independent findings with the browser checks. The owner accepted orchestration and tracking in DEC-0013. The earlier pending state is historical. No second approval is required for a routine handoff.
3. Keep M0-02 on hold. M0-04 needs separate work. Neither a successful pilot nor an owner decision about orchestration qualifies the software or authorizes devices.

## Reproduce the procedure in a separately authorized clean installation

Use the enrolled Mac and verify the source, exact input manifest and trusted workspace before building. The source is in behavioral-tests/walk-2.1.9-map. Run the offline tests first. Use the exact enrolled layout and unchanged inputs from inputs.json. On a clean authorized installation, run `/usr/bin/python3 -IB setup219.py` from the source directory. This creates the private controller and VSIX. The published VSIX alone is insufficient. Verify the controller manifest and extension payload against the release record. ZIP timestamps can differ on rebuild. setup219.py creates a fresh fixed installation under ~/Documents/Codex and refuses an existing destination. Do not remove evidence, repin changed inputs or overwrite a previous build. For future work, review and version a new build and state directory. Install only the reviewed local VSIX and enable Team Task Maps. Reload the window after an update.

Open ForgeMind.code-workspace and start an empty Local → Ask session with GPT-6.1 Terra, default permissions and no attachments. Enter `@walkmap M0-04` once. First use may request Copilot model access. Five model calls use the connected subscription. Only the selected excerpts, role guides, scoped documents, test source and review responses required by the route are sent. There is no offline inference fallback.

Expect four different map fingerprints in Chat followed by a pending owner decision. Each call requires a fresh local permit. If anything stops, preserve the private directory and last journal line. A partial handoff is not proof the receiver completed work. Do not retry a denied request. Disable Walk 2.1.9 in Extensions to withdraw it. Walk Design 2.1.8 remains separate.

## Local verification

From behavioral-tests/walk-2.1.9-map run the following. The first two checks use test inputs and no Copilot calls. The last compares the current installation, project and private records against the original observer files. Later source or map changes should invalidate current-state consistency.

```sh
python3 -IB test_219.py
node test_host.cjs
python3 -IB verify219.py "$HOME/Documents/Codex/Walk-Copilot-2.1.9-902/observations"
```

For the synthetic reproduction, from ForgeMind run `python3 -IB ../shared-copilot/behavioral-tests/walk-2.1.9-map/reproduce.py`. Expect a meaningful step and a nonsense step to pass, and the blank step to fail. A human should still assess meaning. Browser validation used a separate offline Chromium session, not a screen reader or full cold-boot trial.
