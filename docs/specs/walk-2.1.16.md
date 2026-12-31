# Walk 2.1.16 · Supervised repair and independent retest

Build 2.1.1603 · Released 31 December 2026 · [Decision](../decisions/DEC-0020_2026-12-31_walk-2116-release_v01.html) · [Manual](../crewcendo-manual.html)

## Accepted scope

[VAL-0036](../validation/VAL-0036_2026-12-31_walk-2116-repair-retest_v01.html) records the original prompt, all eight handoffs and the review before acceptance. DEC-0020 supersedes its pending status. Builds 1601 and 1602 remain historical attempts. The final run used nine fresh role requests through one Copilot account in VS Code Local → Ask. The route was fixed. The single permitted change restored the original XP calculation in a private copy.

## Replay on the original Mac

1. Open Crewcendo.code-workspace at the released revision with the sibling PromptQuest checkout at eef0887. Preserve ~/Documents/Codex/Walk-Copilot-2.1.16-1603 outside Git. Do not reuse the locked chat.
2. From the root run `python3 -IB behavioral-tests/walk-2.1.16-retest/test_retest.py`. Expect 13 passes including refusal of an invalid edit, a failed retest, a veto and an approval attempt.
3. Run `python3 -IB behavioral-tests/walk-2.1.16-retest/audit.py`. Verify 653ea1b080ce, B repaired, A defective and eight revisions ending at fec85fa50960. Compare with task 026-repair-retest T001. Any discrepancy requires investigation. Keep the original inputs, records and pins.
4. Run `python3 -IB task-map/finish.py . F10`. Expect Verified. Check the roadmap for accepted F10 and proposed F11.
5. For the browser check run `node behavioral-tests/walk-2.1.16-retest/integration.cjs /path/to/playwright /path/to/chromium ../PromptQuest` with the installed Playwright module and Chromium executable. Compare the output with browser-check.json. Use only synthetic inputs.

## Limits

Sentinel received the test evidence after Probe classified the samples. Follow-up checks verified receipt consistency, corrupted save handling and a failed save with a synthetic draft. Local hashes cannot prove OS integrity. Privacy warnings can miss sensitive data. A scoring fixture cannot establish full game correctness.

The local build used QuickJS 2026-06-04 from https://bellard.org/quickjs/quickjs-2026-06-04.tar.xz with SHA-256 b376e839b322978313d929fd20663b11ba58b75df5a46c126dd19ea2fa70ad2a. The source archive, compiled worker, VSIX and private session data are excluded from this source release. The original setup script documents the one-use build and requires the original pre-run inputs. The isolated worker has no general shell. Live model requests sent selected project context to Copilot.

PromptQuest remains open for family playtesting. F11 and the paused Run phase require separate direction.
