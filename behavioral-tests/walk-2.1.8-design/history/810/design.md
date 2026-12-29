# M0-02 · Proposed ADRs A–O · design only

Each letter is a proposed decision record including design, downside or remaining risk, custodian and planned verification. Human engineering roles own the listed evidence. Agents advise only. Unverified controls disable use. No owner assignment, deployment, release or physical acceptance here. M0-01 permits design. SUP-01 and SEC-01 precede implementation. M0-15 precedes operation.

## A · Storage lead · durable history

Core means one shared logical service. All trusted operations below are performed by K's independent authority process. Both consoles use requestId, jobId, expectedRevision and closed arguments. Reject paths, endpoints, caller identities and cross-job references. In one SQLite write transaction (BEGIN IMMEDIATE, FULL on verified internal storage) recheck actor, scope, revision, session, role, policy and dependencies. Unique actor/job/requestId binds operation, revision, policy and canonical input digest. Changed binding INVALID_INPUT. Freshly authorized exact replay returns historical outcome and staleness only. Append immutable revision, dependency links, invalidations, outcome and audit atomically. Repeat jobs start fresh. Never automatically resend or resume. Timeout requires scoped lookup or UNKNOWN_OUTCOME and freeze.
Authority-only SHA-256 objects use staged exclusive creation, verified digest and length, flush and no-replace publication before database reference. Unreferenced orphans inaccessible. Rehash reads. Deny updates/deletes on history via triggers and fixed statements. Verify mutable indexes against history and independent authenticated checkpoints. Freeze on mismatch, rollback or uncertainty. Test orphan, corrupted read, concurrent replay and altered history. Privileged compromise requires independent recovery.

## B · Storage lead · publication

Use only existing M0-D4. External volume unqualified. Verify stable mount, effective ACL, exclusive ownership, directory identities, durability and no-replace support. No parent creation, fallback, links or overwrite. After E reserve names and exclusively stage oriented DEV synthetic STL then checksum manifest on same filesystem. Bind source/output digests, revision, units and transform. Reinspect under L/M. Flush pair and directories. Atomically move directory without replacement under E, flush parent and recheck before completion. A partial pair never qualifies. Test interrupted moves, swapped links and name races. No watcher or transfer.

## C · Safety lead · boundaries

No printer route, LAN, cloud fallback or production adapter. Tests use scripted fakes. Future qualified model requires pinned loopback identity, digest and endpoint. Only current opaque references and reviewed dimensions with units enter inference. No raw files, names, free text or keys. Log categories only. Embedded instructions inert. No command, shell, SQL, URL or tool execution. Guardian rejects print with non-executable review reference. Separate denied request audit from empty device spy. Test substitutions and hostile text.

## D · API lead · shared closed contract

Both consoles use A and exactly inspect(artifactId), analyze(artifactId), propose(reportKeys), changeUnits(units), selectCandidate(candidateId), reject(reviewId), defer(reviewId), export(candidateId), reviewBlockedPrint(candidateId), history(cursor), lookup(originalRequestId), checkHandoff(exportId). Authority resolves M0-D4 internally. Results respectively scoped reports, proposals, revisions, recorded outcomes, export receipt, print denial, history, historical status or instantaneous N verdict. No auto-selection. Recompute after corrections without model. Unknown units block adoption/export. Missing machine means UNKNOWN fit, never a pass.
MCP-04 response always requestId, revision, typed result XOR error, warnings, evidenceIds. NOT_AUTHORIZED first on scope or proof failure. For denial of access redact with fresh correlation ID, UNKNOWN revision and empty lists. Preserve internal freeze. Possible write without proof gives UNKNOWN_OUTCOME before any retryable error. INVALID_INPUT malformed or mismatched reuse, STALE superseded evidence, UNSUPPORTED unknown capability, LIMIT exceeded bound, OFFLINE unreachable dependency before effect, BLOCKED policy prohibition. Timeout never success. Test each fault independently plus combinations with uncertainty. History max 50, immutable sequence, expiring opaque cursor bound to actor, session, scope, revision, policy, max and last sequence. Lookup read-only by original actor/job and request ID, no unfreeze.
Proposal is strict UTF-8 JSON up to 4096 bytes depth two, exactly candidateIds (1–8) and reportKeys (1–32), each unique opaque strings. Reject duplicate fields before decoding, extras, coercion, ambiguous, wrong units, fabricated or stale links. Ledger binds each key to actor, job, revision, candidate, report type, algorithm, digest and units. Exact selected set coverage. Require current inspection, units, topology, transform, support, clearance and policy reports plus M for adoption. Source IDs from Ledger only. Test invented key, malformed model value and UNKNOWN units separately. Offline manual inspection. Eight calls, two replans or 120 seconds excluding human waits ends planning.

## E · Recovery lead · serialization

Single gate for edits, policy, sessions, revocation, final move and handoff. Commit unique pending intent reserving job, dependencies and destination before staging. Earlier edits stale export. Later conflicting mutations BLOCKED without queueing. Withdrawal proceeds via H. Under gate recheck intent, lease, authorization generation, session expiry, evidence, revision and permissions immediately before move. Prior withdrawal prevents publication. Later withdrawal denies future controlled checks only. Independent copies remain readable.
After fencing prior writer only freshly authenticated local owner reconciles read-only observations with files, hashes and journal. Exact pair historical only. Proven incomplete or absent aborts and burns names with quarantine. Record conclusive resolution and clear reservation atomically once. Reject stale resolution. Uncertainty freezes indefinitely. Future uncertain device write requires comparison with observed state and fresh approval. Test both orders and restart on either side of move.

## F · Data lead · bounded records

Closed schemas. IDs case-sensitive ASCII letters, digits, underscores or hyphens, length 1–64. Job requires id, operatorId, intent (plain text up to 512 characters), positive 64-bit revision, createdAt/updatedAt UTC RFC3339, originalDigest, units (mm, inch or UNKNOWN) and immutable references to transforms, materialLots, machineSnapshot, profile, patch, slicerBuild, gcode, validatorVersion, findings, modelDigest, approvals, remoteIdentity and outcome. References typed SHA-256 (64 lowercase hex), including collection documents, or explicit tagged UNKNOWN if unavailable. Machine has id, revision, identity digest, dimensions mm (three positive finite values), capability digest and DETACHED state. Missing machine or values UNKNOWN. No implicit defaults.
Audit authenticated actor, time, request, action, reviewed revision, exact evidence digest, policy and outcome. Human rationale is optional and preserved when supplied. Replay original bytes, omit each required field, alter digest, race duplicates and revoke before commit. No partial changes.

## G · Operations lead · sole writer

Supervisor verifies permissions and former process exit. Authority holds process-exclusive lease via nonblocking exclusive flock on permanent verified internal regular file, private parent, single link, no symlink, close-on-exec. No fork or rotation. Increment durable writer epoch before service, check on mutation, fence stale replies, preserve old intents. Test competing startup and replaced lock. Deny uncertain ownership. Advisory locks alone cannot exclude hostile processes.

## H · Recovery lead · withdrawal journal

In one transaction append withdrawal and audit, advance generation, invalidate dependent grants and handoffs and freeze pending intents. Bind job, revision, export ID, actor, policy, generations, evidence and pair digests. Acknowledge after commit only. On fault stop. Lost acknowledgment means uncertainty, stop use and require reconciliation. On restart or authority disconnect invalidate entire previous epoch including every pair even if no withdrawal committed. Historical completion never restores permission. Withdrawn pair permanently fails within ForgeMind. Require distinct fresh request. Test process exit before and after commit.

## I · Identity lead · bootstrap

Trusted local owner console provisions M0-D3 salted hash and KDF parameters only in internal owner file 0600, private parent 0700. Refuse missing or unsafe files. Provision loopback-only HTTPS certificate and key under authority identity. Independently compare certificate fingerprint in trusted terminal before pinning in dedicated client profile. No warning override. Refuse untrusted or expired certificate and wrong Host/Origin including port. No proxy trust. Recovery requires authenticated offline owner reprovision, rotation, fresh pin and invalidation of every session. Test wrong credentials, substituted cert, invalid pin and reset.
Terminal verifies kernel peer on restricted Unix socket with approved mapping and connection binding. Rate-limit web login. Register fresh nonextractable in-memory P-256 client key by proof in authenticated login. Rotate random Secure HttpOnly SameSite=Strict host-only cookie. CSRF proof for writes. No rebinding via cookie. Every web operation requires ECDSA SHA-256 over canonical single-use random nonce challenge bound to session generation, origin, job, revision, operation, input digest and request ID. Limit outstanding challenges. Expire at 30 seconds. Verify current key, consume atomically and recheck at commit. Both interfaces expire after 15 idle minutes. Challenges never renew. Revoke on logout, role change, sleep or restart. Fail closed on uncertain time. Test replay and copied cookie. Compromised client remains a risk.

## J · Worker lead · confinement

Separate restricted identities and default-deny process policy before parsing. Empty environment. No inherited handles except bounded pipes. Deny network, credentials, protected mounts, audit and device access. Read-only stream. Ledger validates replies. Enforce 100 MiB, two million triangles, 2 GiB memory and 60 seconds. Terminate group on excess, discard partials, return LIMIT. No silent repair. Supervisor must verify all restrictions or deny launch. Test each threshold, positive bounded analysis and access denials.

## K · Security lead · authority

OS supervisor verifies separately anchored immutable image, permissions and inventory. Authority alone owns protected state, Ledger, policy, journal, sessions and publication under separate account. Pinned OS, SQLite, crypto and reviewed first-party code only. Confine to state, loopback UI, IPC and M0-D4. No dynamic plugins. Untrusted orchestrator and optional dependencies use J, no authority files, handles, keys or RPC. Authority initiates data pipes, checks proof directly and rejects stale, unsolicited or cross-job replies. Static digest-pinned console, CSP hashes, no dynamic markup, frames, remote loads, eval or service worker. Render filenames as text. Revoke on drift. Compromised writer or OS requires independent stop, isolation, preserved evidence and trusted offline rebuild.
Release manager verifies signed manifest, locks, digests, dated advisories, static and secret scans, threat review and privilege diff. Block drift, critical and sensitive high findings. Record owned residuals. AT-23 independently denies missing review, critical issue and unsigned privilege expansion. Clean control needs maintainer review, rollback, new version, audit and invalidation. Test compromised package writes and forged records.

## L · Geometry lead · verification

Two confined implementations independently receive immutable STL directly, distinct nonces, parser dependencies, identities and channels. Bind results to verifier, source digest, epoch, transform and revision. Reject replay, wrong identity, mismatch, collusion via M, missing or incomplete checks. Authority compares typed facts without parsing mesh. No vote.
Exact mm triple identity sorted lexicographically, normalize signed zero, never epsilon-weld. Binary32 exact, decimal bounded rational. Reject ambiguity, nonfinite values, malformed data or missing units for adoption. Inches multiply by 127/5. Bounds max minus min per axis. Identity and right-handed quarter turns X and Y only. Count faces, edge-connected components and directed occurrences per undirected edge. Flag zero cross product, open, nonmanifold or inconsistent edges and disconnected vertex fans. Report coverage of exact intersection tests including coplanar overlaps except shared boundaries. Incomplete or defective means UNKNOWN volume. Only for single closed oriented manifold with full checks use absolute sum of oriented triple products divided by six. Contact area and overhang heuristic only. Compare canonical triangle multisets preserving winding and exact transformed bounds after read-back. Lossy encoding blocks. Test AT-10 synthetic 20 mm cube and volume 8000 cubic mm within 0.1 percent. D08 physical tolerances undecided, no live use.

## M · Verification lead · independent evidence

Worker agreement insufficient. Require pre-reviewed offline signed golden fixture record under O with exact source, units, transform, expected metrics, topology and output digest derived independently from known construction. Authority checks both results and hashes actual output under gate. Reject one forged worker with valid references, two matching false answers, substituted output and missing reference separately. Require positive fixture control. No qualified inventory today. Other inputs unverified inspection only. Broader export requires reviewed design.

## N · Storage lead · manual limit

No automatic transfer or watcher. Both consoles invoke checkHandoff(exportId) under A and E. Rehash controlled pair, compare live Ledger, current actor, policy, epoch, units, authorization, inventory and receipt under gate. Deny withdrawal, offline, uncertainty, mismatch or missing proof. Redacted denial audit. Log successful checks with instant only, no reusable permission. After withdrawal warn that external copies still open and must be isolated by operator. No control of external applications. Test withdrawal either side of check and a detached copy. No printing.

## O · Compromised fixture signer

Release security lead owns stolen-key risk including unsafe parts. Separate offline signer and release custodian. Independently pin reference digest and active key ID under separate release root. Enforce monotonic version, expiry and revocation. Deny stale or uncertain state. On suspicion stop independently, invalidate grants, quarantine, revoke, require offline rotation, reviewed new image and fresh references. Never restore revoked keys. Test validly signed substitution, rollback, revoked reference and clean control. Dual-root compromise requires independent rebuild. Custodians unassigned, export disabled.

Mac development experiments used synthetic SQLite child exits, temporary signatures and a restricted child denied fixture reads, writes and sockets alongside successful bounded arithmetic. No product tests or power-loss evidence implied.

## SEC-01 review register
Each named lead is the proposed human owner. No actual assignment or acceptance.


Each line gives abuse and flow, control, remaining exposure and possible future physical harm, responsible role and required synthetic evidence. All evidence pending. No device access. For each denial require no unauthorized state change, redacted audit and empty device spy.

- AI integration lead · injection · file author → parser → model. Suppress names and headers. Encoded instructions may bias orientation and weaken a print. Planner verifies hostile header and name never enter a request.
- Data integrity lead · fabrication · model → Ledger. Require exact citations and independent checks. Common defects may hide wrong scale and cause collision. Ledger substitutes one invented value and expects refusal.
- Web security lead · csrf · foreign site → web. Require CSRF token plus bound proof. Compromised browser may cause unintended motion later. Web rejects missing token and foreign origin.
- Web security lead · host · rebinding site → loopback. Exact Host and Origin. Misconfiguration risks unsafe changes and injury. Web rejects rebound address and wrong Host independently.
- Identity lead · session · thief → job. Require current key proof. Compromised client could alter work and cause burns. Identity rejects fixed ID, copied cookie and replay.
- Console engineering lead · script · uploader → display. Text-only rendering with CSP. Browser flaw could spoof review and cause injury. Console verifies inert markup with no action.
- Geometry lead · mesh · file author → worker. Reject ambiguous, malformed, oversized inputs under J. Parser defects may hide unsafe geometry. Print rejects NaN, truncation and excess independently.
- Inference operations lead · endpoint · configuration → inference. Pin exact loopback service. Compromised local service may mislead placement and cause collision. Planner rejects LAN, redirect or cloud before sending.
- Storage lead · export · caller → destination. Apply B. Copied stale files risk bad prints. Storage rejects traversal, links and overwrite independently with unchanged originals.
- Data integrity lead · revision · competing user → authorization. E and H invalidate grants. Prior copies risk incorrect scale and collisions. Ledger races units change both ways and checks restart.
- Release manager · promotion · operator → demo. Persistent DEV labels and no promotion route. Human confusion could cause unsafe use. Verify rejects demo as acceptance evidence.
- Supply chain lead · dependency · supplier → service. K enforces isolation. Base compromise risks forged jobs and injury. Release tests AT-23 and unauthorized journal writes.
- Network operations lead · lan · unknown client → web. Loopback bind and inbound denial. Routing errors could expose controls and cause injury. Operations verifies no remote session.
- Device safety lead · controller · substituted device → adapter. Adapter absent. Future misidentification risks motion or heat. Guardian rejects fake controller and raw command before any device call.


ADR register for the design. Sections A through O are proposed decisions, not approvals. All product evidence pending. For every risk require a synthetic denial and successful safe control, unchanged protected data on denial, a redacted audit entry and empty device spy. Independent engineering owners review artifacts. Probe proposes tests, Bastion safeguards, Atlas contracts and Sentinel review are advisory.
