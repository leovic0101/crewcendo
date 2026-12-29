# Walk 2.0.2 · Decision reports and local review

This milestone adds SQLite recovery and operator-mediated handoffs. It does not dispatch agents or execute choices. Crawl remains unchanged. The active store is .walk/walk.sqlite3. The JSON import remains unchanged as historical evidence. The external APFS volume ignores ownership, so restrict use to a trusted Mac with exclusive physical access. Do not store secrets. Do not commit that directory. Use a trusted local account and local filesystem. Report paths and state must be under operator control. The same account can rewrite both files. Checksums detect drift, not identity or malicious replacement of the entire installation.

## Decision policy

W01 · Compass SHALL continue reversible in-scope work without prompting. Changes to authority, external disclosure, cost commitments, architecture, safety, dependencies or acceptance criteria require a report before the affected action. Every Walk decision prompt, including eventual release acceptance, SHALL link to its own standalone report. Stop unsafe actions without offering an override. No role may type the operator's answer. A design choice cannot authorize deployment, release or physical action.

W02 · Scout SHALL record dated, relevant evidence, primary links or identifiable local records, conflicting findings and limitations. Atlas SHALL compare feasible options including the current approach. Anchor SHALL identify initial and ongoing costs, assumptions, sensitivity and exit costs. Sentinel and Bastion SHALL challenge the recommendation and residual risk. Lens SHALL check the executive summary, keyboard flow and static equivalent. Scribe SHALL maintain the register. These are human-supervised responsibilities until agent dispatch exists. A structural pass cannot establish research quality.

W03 · Reports SHALL work offline with an executive summary, recommended option and authority boundary, replayable scenarios, static narrative, alternative comparison, adjustable three-year effort, mitigations, uncertainties, revisit conditions and inline source summaries. Verify through test_no_external_assets and manual checks below. No browser choice grants authority.

W04 · Conductor SHALL reject missing fields, unsupported references, unsafe URLs and path traversal. See test_invalid, test_citations, test_source_url and test_escape. Use consecutive option letters. For each option supply letter, name, fit, effort summary, rationale and comma-separated source numbers. Hours are setup and monthly effort per option. Risks contain severity, event, mitigation, remaining exposure and reference numbers. Scenarios use a name, four ordered labels and an outcome. Sources use title, finding and HTTPS URL or local. Recheck all facts on the report date.

W05 · Conductor SHALL bind choices to the current brief and HTML, serialize competing decisions, reject piped approval and preserve superseded versions. See test_changed_page, test_changed_source, test_revision, test_competing, test_rejection, test_pipe and test_resumption. Changes to runtime or template need review and regeneration where output changes.

## Operator procedure

From the shared-copilot root use Python 3.9 or later on macOS or Linux. No dependency install, network or model credentials required.

1. Run `python3 -I -B walk/test_walk.py`. Expect 12 passes. Run python3 -I -B walk/validate.py for 12 additional disposable recovery and routing tests. Run `python3 -I -B walk/conductor.py prepare` and open the printed file URL. The first example is already prepared on the installed Mac.
2. Verify the decision, ID, revision, authority boundary and source dates. Confirm each source supports the associated claim. Distinguish proposed assumptions from measured results. If evidence is weak, pause and request a new revision.
3. For DEC-0001 choose Stop before commit. Check the last step says Still pending. Replay, stop midway, then use the static transcript. With reduced motion enabled, switching scenarios should not start motion. Verify the same narrative without network access.
4. Confirm default effort A 76, B 48, C 132 hours. Change B monthly to 3. Expect 120 hours and A as lowest effort. Reload to restore. Confirm that the recommendation stays fixed. Check narrow screen layout, keyboard focus and print preview.
5. Run `python3 -I -B walk/conductor.py review`. Follow the printed link and review the exact revision. Return pauses without saving a choice. To decide, enter one option letter or DECLINE. Run `python3 -I -B walk/conductor.py status` and check the choice and report hash. Record environment, observed results, discrepancies and reviewer privately. No additional approval prompt is required.
6. To rehearse safely use a disposable extraction. Edit the generated page and try review again. Expect a stop before input. Restore the original or issue a new revision. Never erase prior decisions to retry. Back up the project and private .walk directory together.

## W06–W09 · Persistence and messaging

W06 · Store the decision and derived state in one BEGIN IMMEDIATE transaction. Use DELETE journaling, FULL synchronous writes and request macOS fullfsync. Serialize writers with a ten-second lock timeout. Replay the event chain and compare both derived tables with SQLite integrity checks before and after edits. Fail closed on missing initialized storage. Tests 01–03, 06, 08, 09, 12. Full replay is appropriate for this small local pilot. Reassess as history grows.

W07 · Preserve the exact accepted DEC-0001 version, operator and timestamp. The one-time migrate command only imports this known legacy record. Rerunning cannot duplicate the decision. Fresh installs start with prepare and no choice. Never resurrect the old JSON as current state after loss.

W08 · Allow 41 fixed directed handoffs from the ten-role Crawl policy. This is an operator-managed local queue. Sender and recipient are labels supplied by the trusted operator, not authenticated agent identities. No autonomous delivery, free text, commands, approval messages or network operations. Do not expose this CLI as an agent tool. Tests 10–11 cover routes, invalid fields, repeated acknowledgment and cancellation.

From the project root use python3 -I -B walk/conductor.py followed by one of these commands. Rehearse offers only in a separate copy.

- offer Compass Atlas question TASK-0001 returns a message ID. Supported subjects are finding, question, evidence and proposal. References use REQ, TASK, DEC, TEST or RISK and four digits.
- inbox Atlas lists pending items. ack ID Atlas consumes once. cancel ID Compass withdraws a pending offer. Neither action grants authorization.

W09 · Verify each backup with the SQLite backup API, event replay and record counts. Restore only to a new directory. Tests 04, 05, 07. The JSON sidecar contains counts, event head and SHA-256. Neither checksum nor local event chain protects against replacement of every trusted copy.

## Recovery procedure

1. Stop all writers. Keep the damaged directory intact. Record the last known good event head and latest decisions independently. Do not reset the initialized marker.
2. In normal operation run python3 -I -B walk/conductor.py integrity then python3 -I -B walk/conductor.py backup. Preserve the named database and matching JSON sidecar together. Keep a separate protected copy of the decision briefs and reports. Same-volume snapshots cannot survive disk loss.
3. Run python3 -I -B walk/conductor.py restore /absolute/path/backup-NAME.sqlite3 /absolute/path/new-recovery-directory. Verify the returned head, counts and sidecar hash against your independent record. Stop on disagreement. A valid older snapshot can omit later events.
4. Rehearse in a clean copy with the identical application and report files. Place the recovered directory at .walk in that copy. Run integrity and status. Compare choice, revision, operator, timestamp and report digest. Reconcile any newer events before requesting a data replacement decision. Never overwrite the working database in place.
5. For replication run Walk · recovery drill in the workspace. Expect 12 passes and the intended volume path. It terminates only fixture processes. Never unplug a mounted drive to simulate a fault.

## Remaining work

Agent authentication and execution isolation must precede autonomous dispatch. The queue currently accepts only operator-provided references. Physical power loss, USB controller failure, independent archival storage and live agent behavior are outside the completed tests.
