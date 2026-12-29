# Crawl 1.1 operator guide

Use a trusted local checkout on macOS or Linux with Python 3.9+. No network, installation or login is needed. In the workspace root run `python3 -I -B crawl/main.py review` or choose VS Code task Crawl 03. For an existing review use Crawl 04 with the ID or append the ID to the command.

1. Verify the displayed scope and candidate digest against your intended checkout. Expect ten roles and 41 manual handoffs. Review both test totals. No role-by-role confirmations are needed.
2. If WAITING_CRITICAL appears first, compare the listed agent files with your known good copy. Only type INCLUDE if the changes belong in this review. This permits testing only. DECLINE rejects the run. A blocked check has no override.
3. At WAITING_ACCEPTANCE type ACCEPT once to accept locally, DECLINE to reject, or press Return to pause. A prompt expires in five minutes. Resume using the same ID. On changed input start a fresh review.
4. Run `python3 -I -B crawl/main.py status ID`. Verify ACCEPTED_LOCAL, matching digest, test evidence and your decision. Record the ID and observed outcome privately. A historical 1.0 decision remains archived. Rejection does not restore files. To roll back, restore the trusted previous package separately and preserve .crawl-runs.

## Repeatable manual validation

Use separate disposable extractions, never the real journal. Record environment, digest, input, actual state and discrepancies for each trial.

* Run review, press Return once, check status, resume and decline. Expect WAITING_ACCEPTANCE then REJECTED with no acceptance event.
* Append a harmless line to agents/forge.agent.md before review. Expect Forge listed. INCLUDE must lead to tests and a separate final prompt. Decline it.
* In a fresh copy change the first send: false to send: true. Expect BLOCKED without any approval prompt.
* Reload each trusted workspace. Check the picker for one of each role. Select each specialist with synthetic context and verify its project guide, read-only tools and manual handoffs. Record discrepancies. Live model use requires separate permission and sign-in.

Diagnose failures with `python3 -B -m unittest discover -s crawl` and `python3 -B behavioral-tests/test_runner.py`. Preview with `python3 -B behavioral-tests/run.py plan`. These checks do not establish live model quality. Never delegate your terminal or journal to an agent. Hashes detect drift against trusted files and cannot authenticate a person or defend against a compromised account.
