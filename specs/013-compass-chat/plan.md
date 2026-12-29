# Implementation plan
1. Verify 2.1.6 runtime and input digests. Create a private sibling with separate history, database and pinned adapter. Package the local extension with a manifest digest.
2. Bind an explicit Local participant to ForgeMind. Pass one typed goal through standard input. Verify trust, roots, files, model and policy before generation. Treat external drive contents and model output as untrusted.
3. Keep planning adaptive and correction bounded. Stop on denials. Route only the review ID back to the read-only view. Require an operator session with separate proof for any decision.
4. Exercise real Chat, offline regressions and a disposable decision. Keep release acceptance pending. Preserve 2.1.6 as a fallback if VS Code removes the participant API.

Trust assumptions include the Mac account, VS Code extension host, installed extension and local inference service. Same-account malware and other privileged extensions are outside this boundary. Review any future native handoff for permission inheritance, prompt leakage, retry and tool isolation before migration.
