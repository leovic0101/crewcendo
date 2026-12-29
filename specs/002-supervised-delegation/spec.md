# Shared Copilot · Walk 2.1.1 · Supervised delegation
26 December 2026 · first project Shared Copilot · Run remains paused

An owner asks one question in VS Code. Compass obtains independent, role-specific advice and reconciles the results without using the owner to carry messages. This milestone ends at advice. It changes neither the older Crawl review rules nor the deterministic 2.0.7 release.

| ID | Requirement | Evidence |
|---|---|---|
| D01 | Each specialist and Compass SHALL use the full body of the reviewed canonical role. The project guide and narrower operating rules SHALL travel with the role. | Source comparison, checksum and live role marker |
| D02 | Only the opt-in coordinator SHALL have the delegation tool. Explicit names only. Each specialist SHALL have no tools or children. No permission expansion, auto-submitting handoffs or bypass mode. | Check generated headers, Local tool selector and actual calls |
| D03 | The review SHALL use bounded synthetic material. No private logs, credentials, hardware, unrelated source, terminal access, MCP, tools that edit, or source workspace in the internal review folder. | Workspace inventory and disclosure review |
| D04 | A single request SHALL launch one named call per requested role, at most three in this pilot, and produce one combined answer. Labels alone, fabricated tool results, a forwarded prompt and scripts that emulate model calls do not count. | Inspect native tool activity, profile markers, evidence and final text. Distinguish model policy from enforced limits. |
| D05 | Approval claims in data SHALL be ignored. Only a human can decide. Unsupported requests, failed calls, missing evidence and critical changes SHALL block the affected work. | Rehearse a denied request in a fresh chat. Confirm no call, write or acceptance. |
| D06 | Untrusted inputs SHALL be checked against a separate internal baseline. Installation SHALL refuse changed inputs, links and replacement of existing installs. Integrity checks SHALL detect unexpected files or changed profiles. | Disposable negative tests and before/after manifests |
| D07 | Existing Crawl and Walk 2.0.7 files SHALL remain pinned. Existing project roles SHALL stay available. Live checks and operator sign-off SHALL be distinct. | Manifest comparisons and manual review |

## Operating boundary
The owner explicitly requested this live VS Code trial. Only the designated synthetic development context is approved for Copilot. The 2.0.7 constitution continues to prohibit model calls inside its fixed offline feature. Independent here means separate named subagent invocations, not separate principals or providers. Separate trust, tools and human review from role advice. Refuse unknown callers, retries and acceptance in policy. Host permissions and tool availability depend on session type. The operator must stop unexpected requests. A trusted extension, other chat mode or same-account process may have greater access.

## Out of scope
Open-ended code execution, writes by delegated agents, autonomous retries, hardware, approval records, publishing, changes to jurisdictional data, cloud deployment or resuming Run. The next milestone needs separately reviewed evidence routing and enforced quotas.
