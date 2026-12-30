# Walk 2.1.10 · Supervised remediation pilot

[Decision and transfer evidence](../validation/VAL-0027_2026-12-30_walk-2110-m004_v01.html) · [Requirements](../../specs/020-dynamic-remediation/spec.md) · [Tasks](../../specs/020-dynamic-remediation/tasks.md)

Build 2.1.1003 was released on 30 December 2026 for supervised dynamic orchestration and automatic handoff tracking. [Owner decision](../decisions/DEC-0014_2026-12-30_walk-2110-release_v01.html) · [Manual](../MAN-0007_2026-12-30_walk-2.1.10-user-manual_v01.html). ForgeMind M0-04 remains open for verification. The recorded run is complete and locked. Use the offline replay below to inspect it.

## How the live run worked

1. Open the enrolled ForgeMind.code-workspace on the Mac with Team Task Maps active. Keep the existing trust boundary, default permissions and hooks enabled. The Copilot model receives scoped development material. Keep secrets, private designs and device data out of scope.
2. In a fresh local VS Code Copilot Chat, select Ask and the named subscription model GPT-6.1 Terra. Use the installed Walk participant and send exactly `@walkremedy M0-04` once. Do not attach files or tool references. The standard Compass picker does not start this controller.
3. Watch ForgeMind docs/task-map.html. Refresh a file viewer if necessary. Compass can choose Lens, Scribe or Bastion as needed. Probe independently examines the original, Forge selects a permitted edit and Sentinel challenges the tested patch. Each specialist returns to Compass. The controller verifies the page before allowing the next request.
4. A stop or missing revision means stop and inspect the history. Never forward text to another agent, clear a lock or loosen permissions to resume. One approved input set supports one run. The applied edits now differ from those inputs. A future run requires a newly reviewed baseline and separate build.
5. Inspect the final summary and local diff. Only the human owner may accept. Viewing the report has no side effects. The model cannot apply changes, mark tasks accepted or release software.

## Check the evidence without another model request

From the Shared Copilot root on this Mac, with Python 3 and Node installed, run the following. Keep Python assertions enabled.

```sh
cd behavioral-tests/walk-2.1.10-remedy
node test_host.cjs
python3 -IB test_2110.py
python3 -IB verify.py "$HOME/Documents/Codex/Walk-Copilot-2.1.10-1003/observations"
python3 -IB quote.py /Volumes/dev/development/forgemind
```

Expect six host denials, six controller tests, six unique handoff receipts and four rejected evidence mutations. Unit tests read the original four changed inputs from local ForgeMind Git history and check all pinned digests. The live controller rejects changed inputs. The verifier reads private local captures and checks the journal prefix. It cannot establish authenticity against a compromised Mac account.

For the browser replay, run `node /absolute/path/to/browser.cjs PLAYWRIGHT_MODULE CHROMIUM_EXECUTABLE /Volumes/dev/development/forgemind` from the private observations directory, substituting the local module and executable paths. No download is required on the tested Mac. Keep raw responses, source snapshots and grants out of Git.

The scoped requests use the shared agent definitions and project guides through the VS Code language model API. Each receives fresh context and no model tools. This pilot covers a finite set of documentation edits. It does not enable unrestricted code generation or general project routing.
