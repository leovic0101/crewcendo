# M0-02 · Proposed ADRs A–R · design only

Design only. All internal component calls remain local. SUP-01 and SEC-01 precede implementation. M0-15 precedes operation. Human leads own verification. Roles advise only.
## A · Storage lead · durable history

Both consoles share Core under K’s independent authority process. Require requestId, jobId, expectedRevision and closed inputs. Reject paths, endpoints, identity claims and cross-job IDs. Within SQLite write transaction (BEGIN IMMEDIATE, FULL, verified internal storage), recheck actor, scope, dependencies, session, policy and revision. Unique actor/job/requestId binds action, policy, revision and input digest. Changed binding INVALID_INPUT. Authorized exact replay historical only. Atomically append revision, dependencies, invalidation, audit and result. Never automatically resend or resume. Timeout freezes pending lookup.
Immutable SHA-256 objects. Exclusive stage, flush, no replace, verify length and digest on reads. Reference only durable objects. Deny history edits. Freeze on drift.
## B · Owner scope · inspection only
Synthetic inspection and DEV history only. No output directory, M0-D4, downloads, transfer, publication, acceptance or physical routes. No runtime switch. Repeat jobs start fresh. Deny clean, traversal, link and overwrite export before destination I/O. ADR 0002 exit deferred. Expansion needs new review.

## C · Safety lead · boundaries

No printer route, LAN, cloud, slicer or production adapter. Scripted fakes only. Future local model requires pinned loopback endpoint and digest. Send only O aliases and reviewed dimensions with units. No raw input, names, secrets or executable output. Embedded instructions inert. Guardian refuses print. Separate denial audit from empty device spy.

## D · API lead · shared closed contract

Both consoles share inspect(artifactId), analyze(artifactId) → reports, propose(reportKeys) → candidates, changeUnits(units) → revision, selectCandidate(candidateId), reject(reviewId), defer(reviewId) → recorded preference only. history(cursor), lookup(originalRequestId) → history only. export(candidateId), reviewBlockedPrint(candidateId), checkHandoff(exportId) always BLOCKED after authentication. No destination capability exists. No auto-selection. Recompute offline. UNKNOWN units block choices. Missing machine means UNKNOWN fit.
MCP-04 response always requestId, revision, typed result XOR error, warnings, evidenceIds. NOT_AUTHORIZED first on scope or proof failure. For denial of access redact with fresh correlation ID, UNKNOWN revision and empty lists. Preserve internal freeze. Possible write without proof gives UNKNOWN_OUTCOME before any retryable error. INVALID_INPUT malformed or mismatched reuse, STALE superseded evidence, UNSUPPORTED unknown capability, LIMIT exceeded bound, OFFLINE unreachable dependency before effect, BLOCKED policy prohibition. Timeout never success. Test each fault independently plus combinations with uncertainty. History max 50, immutable sequence, expiring opaque cursor bound to actor, session, scope, revision, policy, max and last sequence. Lookup read-only by original actor/job and request ID, no unfreeze.
Proposal is strict UTF-8 JSON up to 4096 bytes depth two, exactly candidateIds (1–4) and reportKeys (exactly eight per candidate, max 32), unique aliases per O. Reject duplicate fields before decoding, extras, coercion, ambiguous, wrong units, fabricated or stale links. Ledger binds each key to actor, job, revision, candidate, report type, algorithm, digest and units. Exact selected set coverage. Require current inspection, units, topology, transform, support, clearance and policy reports plus independent reference M, one of each per candidate, no sharing or truncation. Test four complete sets and reject five. Authority converts Ledger rows to O aliases before inference. Test invented key, malformed model value and UNKNOWN units separately. Offline manual inspection. Eight calls, two replans or 120 seconds excluding human waits ends planning.

## E · Recovery lead · freshness
Serialize all evidence use, edits and revocations through a single authority queue. Recheck inside A before commit. Invalidate prior choices, proposals, aliases and current displays on revision change. Disconnect hides current view. Test units change before selection (STALE) and after (historical only), concurrent logout and interrupted commit. Never expose a historical result as current. Independent copies remain readable and untrusted.

## F · Data lead · bounded records

Closed schemas. IDs case-sensitive ASCII letters, digits, underscores or hyphens, length 1–64. Job requires id, operatorId, intent (plain text up to 512 characters), positive 64-bit revision as decimal string, createdAt/updatedAt UTC RFC3339, originalDigest, units (mm, inch or UNKNOWN) and immutable references to transforms, materialLots, machineSnapshot, profile, patch, slicerBuild, gcode, validatorVersion, findings, modelDigest, approvals, remoteIdentity and outcome. References typed SHA-256 (64 lowercase hex), including collection documents, or explicit tagged UNKNOWN if unavailable. Machine has id, revision, identity digest, dimensions mm (three positive finite values), capability digest and DETACHED state. Missing machine or values UNKNOWN. No implicit defaults.
Audit authenticated actor, time, request, action, reviewed revision, exact evidence digest, policy and outcome. Human rationale is optional and preserved when supplied. Replay original bytes, omit each required field, alter digest, race duplicates and revoke before commit. No partial changes. Selection records a local inspection preference only.

## G · Operations lead · sole writer

Supervisor verifies permissions and former process exit. Authority holds process-exclusive lease via nonblocking exclusive flock on permanent verified internal regular file, private parent, single link, no symlink, close-on-exec. No fork or rotation. Increment durable writer epoch before service, check on mutation, fence stale replies, preserve old intents. Test competing startup and replaced lock. Deny uncertain ownership. Advisory locks alone cannot exclude hostile processes.

## H · Recovery lead · withdrawal journal
Commit withdrawal, generation, invalidation, audit and state commitment together. Under E advance a separate authenticated monotonic anchor outside restores by compare-and-swap from previous checkpoint to R. Require fresh match before each transaction and readback before responding. Invalidate sessions and epochs on restart. Freeze on mismatch, uncertainty or crash between writes. Test restores before and after commit. No automatic rebase. Anchor not provisioned.

## I · Identity lead · bootstrap

Trusted local owner console provisions M0-D3 salted hash and KDF parameters only in internal owner file 0600, private parent 0700. Refuse missing or unsafe files. Provision loopback-only HTTPS certificate and key under authority identity. Independently compare certificate fingerprint in trusted terminal before pinning in dedicated client profile. No warning override. Refuse untrusted or expired certificate and wrong Host/Origin including port. No proxy trust. Recovery requires authenticated offline owner reprovision, rotation, fresh pin and invalidation of every session. Test wrong credentials, substituted cert, invalid pin and reset.
Terminal verifies kernel peer on restricted Unix socket with approved mapping and connection binding. Rate-limit web login. Register fresh nonextractable in-memory P-256 client key by proof in authenticated login. Rotate random Secure HttpOnly SameSite=Strict host-only cookie. CSRF proof for writes. No rebinding via cookie. Every web operation requires ECDSA SHA-256 over canonical single-use random nonce challenge bound to session generation, origin, job, revision, operation, input digest and request ID. Limit outstanding challenges. Expire at 30 seconds. Verify current key, consume atomically and recheck at commit. Both interfaces expire after 15 idle minutes. Logout revokes immediately. Test fixation, theft, replay, expiry.
## J · Worker lead · confinement

Separate restricted identities and default-deny process policy before parsing. Empty environment. No inherited handles except bounded pipes. Deny network, credentials, protected mounts, audit and device access. Read-only stream. Ledger validates replies. Enforce 100 MiB, two million triangles, 2 GiB memory and 60 seconds. Terminate group on excess, discard partials, return LIMIT. No silent repair. Supervisor must verify all restrictions or deny launch. Test each threshold, positive bounded analysis and access denials.

## K · Security lead · authority

OS supervisor verifies separately anchored immutable image, permissions and inventory. Authority alone owns protected state, Ledger, policy, journal, sessions and internal history under separate account. Pinned OS, SQLite, crypto and reviewed first-party code only. Confine to state, loopback UI, IPC only. No dynamic plugins. Untrusted orchestrator and optional dependencies use J, no authority files, handles, keys or RPC. Authority initiates data pipes, checks proof directly and rejects stale, unsolicited or cross-job replies. Static digest-pinned console, CSP hashes, no dynamic markup, frames, remote loads, eval or service worker. Render filenames as text. Revoke on drift. Compromised writer or OS requires independent stop, isolation, preserved evidence and trusted offline rebuild.
Release manager verifies signed manifest, locks, digests, dated advisories, static and secret scans, threat review and privilege diff. Block drift, critical and sensitive high findings. Record owned residuals. AT-23 independently denies missing review, critical issue and unsigned privilege expansion. Clean control needs maintainer review, rollback, new version, audit and invalidation. Test compromised package writes and forged records.

## L · Geometry lead · verification

Two confined implementations independently receive immutable STL directly, distinct nonces, parser dependencies, identities and channels. Bind results to verifier, source digest, epoch, transform and revision. Reject replay, wrong identity, mismatch, collusion via M, missing or incomplete checks. Authority compares typed facts without parsing mesh. No vote.
Exact mm triples, signed zero normalized. No epsilon welding. Reject nonfinite or ambiguous data. Inches ×127/5. Compare canonical triangle multisets preserving winding and exact bounds under identity or X/Y quarter turns. Reject lossy encoding. Require closed consistent single manifold, valid vertex fans and full intersection coverage before volume. Otherwise UNKNOWN. Absolute oriented triple product sum divided by six. Contact and overhang estimates only. AT-10 20 mm cube, 8000 cubic mm within 0.1 percent. D08 physical tolerances pending.

## M · Verification lead · evidence
Restrict verified comparison to built-in synthetic fixtures. Independent reviewer pins a golden fixture record in the authenticated image, binding source hash, exact units, transform, expected measurements and geometry. Require both workers and exact match to this record. Unknown or disputed inputs can show unverified diagnostics only, never candidates. Compromised fixture signer alone cannot replace an independent image pin. Test two identical fabricated results and a substituted fixture. Unqualified fixtures block verified results.

## N · Release lead · DEV boundary
Every record, view and report carries DEV SYNTHETIC plus immutable origin, build, revision and content digest. No acceptance writer, signing identity or production mount. Walk receipt covers draft retention only. Downstream acceptance must require independent production signature over origin, purpose and digest under production-only trust. Reject DEV, absent proof, removed labels, relabeling and byte substitution. Test all cases with zero promotions or device calls. Screenshots are never evidence.

## O · Data lead · citations
A report key in a model exchange is ONLY a temporary alias. Mint independent 128-bit random lowercase hex aliases per request for candidates and reports. Keep the mapping inside Authority, bound to session, request, job, revision, epoch and policy, expire after 30 seconds and consume once even on rejection. Never disclose Ledger IDs, secrets or key material. Resolve all aliases locally before displaying any assertion. Show DEV, type, units, revision, algorithm and digest from authorized records only. No links. Reject wrong scope, stale, foreign or incomplete citations. Clear dependent results. Test substitution across jobs and replay.

## P · Security lead · assets, flow and permissions
Protect fixture bytes and names (confidentiality), measurements, units, revisions, journal, citations and DEV origin (integrity), bounded CPU, memory and audit capacity (availability), sessions, keys and trust roots (authority). Synthetic data only. No production identities or shared users.
End-to-end boundaries: trusted offline provisioning → supervisor validates image, pins, checkpoint, synthetic fixture manifest and immutable single owner/job ACL → authority imports by opaque fixture ID. Local owner → terminal peer or loopback browser login I → authenticated request A → authority checks ACL → J workers receive read-only bytes → L/M comparison → Ledger → optional local model receives O references and measured values only → untrusted proposal → authority revalidates D → escaped DEV view to same owner. Audit stays internal. No direct client access to workers, Ledger, model or checkpoint. No external egress. Connected Walk design is separate.
Only prebound job owner with fresh proof may use D inspection operations on own job. No positive export, handoff or print. No grants to services, workers, agents or model. Recheck at commit. ACL changes require offline reprovision, audit, epoch rotation and invalidation. Test foreign owner and removed grant.
Pre-auth denial records ANONYMOUS, trusted time, fresh correlation ID, category and denial only. Never trust claimed identity. Authenticated denial adds internal actor only. No raw input. Separate bounded durable audit under authority control. On saturation or failure lock service. No change to jobs on denial. Test anonymous, wrong job, flood and full disk. Owner account compromise remains a stop condition.

## Q · API and recovery leads · remaining decisions
Authority destroys the alias table after validation. Persist validated proposal against durable internal rows. Issue a separate opaque UI selection ID bound to authenticated session, job, revision, policy and evidence, never sent to model. Recheck at use. Reject expired model IDs as selections. Missing machine fields use literal string UNKNOWN. Canonical signed payloads and digests use RFC 8785 UTF-8, closed schemas, no duplicate keys, decimal strings for positive int64 revision and expectedRevision, no binary floats in proofs. Server constructs challenge with purpose and fresh nonce. Client checks against intended action before signing.
Independent anchor service on protected internal identity outside backups permits only authenticated sequential compare-and-advance. Offline maintainer initializes genesis once with empty journal and signed job manifest. No reset on missing anchor. Mismatch requires independent recovery from verified matching snapshot or quarantine and newly provisioned job namespace. No reuse of old IDs. Test wrong chain head, older snapshot, missing service and expired selection.


## SEC-01 review register
Each risk below inherits controls and trust flows A–R. Require one independently reviewed negative fixture per risk plus clean control. Record redacted audit, unchanged protected state on denial and zero device calls. Each line identifies human lead, injected fault and residual harm if later connected. Each lead below owns that risk in this design. Bind acceptance exhibit M002-<risk key> to review.json /1/tests/<key> and /2/controls/<key> plus the matching test result, input digest, revision and reviewer. Human staffing and execution remain implementation gates. These accountable roles prevail over component names or advisory suggestions.
AI integration · injection · hostile name/header → planner bias, weakened print
Integrity · fabrication · invented facts → wrong scale, collision
Web · csrf · missing proof → unsafe edit
Web · host · rebound host → unauthorized change, injury
Identity · session · copied cookie → unauthorized use, burns
Console · script · markup name → spoofed decision, injury
Geometry · mesh · malformed/oversize → missed defects, breakage
Inference · endpoint · remote URL → leaked geometry, bad placement
Storage · export · traversal/link/overwrite → stale copy, collision
Data integrity · revision · stale selection → scale error, collision
Release · promotion · relabeled DEV → unsafe use
Supply chain · dependency · forged component → unsafe job
Operations · lan · remote client → unauthorized motion
Safety · controller · substitution → unintended heating

Authenticate and check scope first. Deny export, handoff and print before parsing arguments. P governs anonymous denials, A governs job writes. Anchor restricted to authenticated local IPC. Human lead labels confer no grants.

## R · Integrity lead · binding and citations
The authority alone advances immutable revisions for verified owner edits. Recompute the checkpoint over namespace, generation, prior checkpoint, journal head and full logical state root. Include policy, ACL, schema, epoch, revocations, configuration, jobs, revisions, dependencies, object hashes, decisions, outcomes, request bindings and audit. Exclude checkpoint itself. Use domain-separated length-prefixed canonical rows in table and primary key order. Verify object bytes. Discard caches and ephemeral mappings on restart. Compute under A, persist commitment atomically with rows. Require independent H match before serving. Freeze on mismatch. Restore ACL, revision or object independently under unchanged journal to test. Costly scans must finish within bounded resources or stop.
Both consoles must cite original source artifact ID and digest locally per recommendation, checking current authorized Ledger row before display and selection. Label each fact MEASURED or ESTIMATE. No estimate resolves UNKNOWN. Withhold dependent advice on missing, forged, cross-job or stale ID. Require exact disjoint union of eight report aliases per selected candidate using private mapping, never array order. Test mixed groups and missing source.
Bound anonymous ingress to 20 requests per second globally before parsing. Refuse excess at transport, count drops separately. No admitted denial loses its audit. Reserve owner recovery capacity. Saturation freezes service. Test flood, disk exhaustion and clean restart. Availability risk remains.
