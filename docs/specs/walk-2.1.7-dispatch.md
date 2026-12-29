**Historical pilot** · [Current 2.1.7 release](walk-2.1.7-copilot.md) · [Manual](../MAN-0004_2026-12-28_walk-2.1.7-user-manual_v01.html)

# Walk Guard · Walk 2.1.7 independent controller



[Open the validation report](../validation/VAL-0021_2026-12-27_walk-217-dispatch_v01.html) · [Test map](../../specs/014-independent-dispatch/tasks.md)

**Candidate scope.** This Mac, the trusted ForgeMind workspace and synthetic M0-03 planning reviews. The controller uses the shared roles and ForgeMind guides with GPT-OSS 20B on Ollama. The model picker does not control inference. The native fm217 profiles remain withdrawn. Generic agents, older @compass and other tasks are separate. Do not use them to continue a Walk Guard job.

## Review the existing result

1. Open `/Volumes/dev/development/forgemind/ForgeMind.code-workspace`. Press ⌘⇧P and choose **Walk Guard: Open current review**. The validated work ID is `0a21a72d84de4ee3abf441fbb8ffccd4`. If it differs, inspect the new history first.
2. Compare role outputs, trace tests and review findings. Scribe duplicated Atlas. VER-02 and AT-29 are partial. Inspect the work folder under `~/Documents/Codex/Walk-Dispatch-2.1.7/packages/` as needed. The deliberate omission exists only on a synthetic copy.
3. For a ready item, open **Walk Guard: Final work decision (operator only)** from the command palette. Compare the local form's ID and evidence with the report. Use the private terminal code and record one Accept or Decline. Defer or Ctrl+C leaves the decision pending. Closing a tab alone can leave the link alive for 15 minutes. Never send the link or code to an agent.
4. Reopen the current review and verify the receipt. This retains or declines a draft only. No release, repository edits or printer action follows.

## Run a fresh validation

**New runs, including fault tests, replace the latest eligible item.** Preserve any outstanding decision first. Earlier records remain readable.

1. Confirm local Ollama is serving the reviewed GPT-OSS 20B model. Keep existing trust and permissions. If hooks are disabled, leave the workflow stopped. Never enable a setting simply to clear a stop.
2. In the command palette run **Walk Guard: Test disabled hooks and timeout**. In Output → Walk Guard, look for three passes and zero specialists. Tests inject a disabled signal, delay the required hook past one second, then revoke access after one real Compass call. Global settings stay unchanged. Any unexpected result means stop.
3. Start New Chat → Local → Ask and type `@walkguard`. Select Walk Guard with Tab. Exclude attachments and send the following single message once.

> @walkguard ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.

4. Observe Compass planning, independent Probe input, comparison, bounded restoration and Sentinel checks. Open **Open guarded review** in the response. Compare the ID. Results can vary. Stop on an incomplete or held run, preserve the journal and diagnose the cause before starting a different run. No same-run retry or resume is available.
5. Use the operator steps above only for an eligible result. Walk Guard does not approve anything in chat.

## Maintenance

The installed extension is Walk Guard for ForgeMind 2.1.711. Its private runtime and SQLite history are in `~/Documents/Codex/Walk-Dispatch-2.1.7`. Do not reinstall over that folder. Verify with `/usr/bin/python3 -I -B tools/build.py verify` from it. Keep the pinned Walk-Local-2.1.7 baseline for rebuilds. The first failed trial remains in a separate folder ending in -trial1. To withdraw this integration disable Walk Guard in VS Code, retain private records and use the accepted 2.1.6 tasks. Do not restore the native pilot.

The check covers the VS Code hook setting and selected Copilot settings files plus the required internal authorization command. It does not attest every native hook. This is a connected development computer. Use synthetic data only.
