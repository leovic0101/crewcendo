**Historical pilot** · [Current 2.1.7 release](walk-2.1.7-copilot.md) · [Manual](../MAN-0004_2026-12-28_walk-2.1.7-user-manual_v01.html)

## Walk 2.1.7 · Independent controller candidate



[Walk Guard operator guide](walk-2.1.7-dispatch.md) · [Validation and limitations](../validation/VAL-0021_2026-12-27_walk-217-dispatch_v01.html)

For synthetic ForgeMind M0-03 use Local → Ask → @walkguard. The independent path reached review after three successful stop tests. The native route below stays suspended. The owner decision remains pending. Walk 2.1.6 is the accepted local release.

## Walk 2.1.7 · Pilot accepted, release blocked

[Owner decision](../decisions/DEC-0009_2026-12-27_walk-217-native-pilot_v01.html) · [Security validation](../validation/VAL-0020_2026-12-27_walk-217-hook-failures_v01.html) · [Current instructions](walk-2.1.7-native.md)

Both missing and timed-out hooks allowed a native worker to start. The four pilot profiles were withdrawn. Use the guarded local tasks. The separate local adapter remains a candidate.

# Walk 2.1.7 · Work with Compass in VS Code Chat

Use this local candidate for a supervised ForgeMind planning exercise. One message produces a draft for review or a documented stop. The example tests a known trace omission on a copy. It cannot modify ForgeMind, authorize a release or contact a printer.

## Send one request

1. Mount the development volume, start Ollama with the reviewed GPT-OSS 20B model and open `/Volumes/dev/development/forgemind/ForgeMind.code-workspace` on this Mac. Confirm the two folders appear in order, ForgeMind then Shared Copilot. Keep the approved trust scope.
2. Open Chat → New Chat. Change the **Copilot** session selector to **Local**. Select **Ask** and leave default permissions in place. Remove suggested context. Type **@compass**, select the Walk Compass participant with Tab and add the rest of this message. Send once.

> @compass ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.

3. Watch the role names in Chat. Compass selects the planning team. Probe works first without specialist output. Compass compares the contributions. A fixed controller enforces verification, one bounded correction and Sentinel review. A repeat adds no independent evidence. Expect several minutes. Avoid parallel submissions.
4. Select **Open Compass review** in the response. Match its work ID with Chat. Expand the statements, comparison, before and after tests and risks. Inspect the four planning files and evidence in `~/Documents/Codex/Walk-Local-2.1.7/packages/<work ID>/`. The command palette's **Walk 2.1.7: Open Compass review** refreshes the latest status.
5. If held, stopped or inconsistent, preserve the record. Identify the cause before starting another request. A new run changes which item is eligible. A previous HTML copy is a snapshot. Do not use another version's dashboard to decide.
6. Only for a ready item, press **⌘⇧P** and select **Walk 2.1.7: Final work decision (operator only)**. Compare the latest ID and evidence with your review. Keep the link and terminal code private. Use the one-time code, select Accept or Decline and record once. To defer, leave it undecided and stop the terminal with Ctrl+C. Closing the browser alone can leave the session open for 15 minutes. Refresh the latest review to check the receipt. Acceptance covers only this draft.

## What runs

Walk Compass uses the [VS Code participant API](https://code.visualstudio.com/api/extension-guides/ai/chat), which is deprecated and limited to Local sessions. The ordinary Copilot model picker does not select this participant’s model. Ollama receives separate requests with the pinned shared agent instructions, ForgeMind guides and scoped evidence. These are local role executions. Native Copilot subagent delegation remains unverified here. No model tools or chat history reach the controller. VS Code can retain chat and use connected services. Treat this Mac as connected and keep secrets out of prompts.

The participant requires the exact trusted workspace. Ask is the tested mode. Enforcement comes from the controller, independently of the UI setting. Only the typed goal passes through. Avoid attachments, inline references, commands and multiple task IDs. If Walk Compass is missing, verify Local mode and the installed Walk Compass for ForgeMind extension (2.1.701). Reload the window after saving work. If unavailable, the [2.1.6 terminal workflow](walk-2.1.6.md) remains separate. Disable the extension to roll back Chat integration. Preserve the internal folder and all receipts.

[Validation report](../validation/VAL-0018_2026-12-27_walk-217-chat_v01.html) · [Test map](../../specs/013-compass-chat/tasks.md)
