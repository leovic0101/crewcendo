# Crawl 1.1 · local release review

A routine decision is reversible, local, within agreed scope and existing permissions, with unchanged security, cost, dependencies and acceptance criteria. Examples include running offline tests and choosing test order. Replacing a dependency, disclosing data, weakening checks or changing a public contract needs a human decision. When uncertain, pause the affected work and present consequences, options and a recommendation. This is team guidance. The CLI enforces only the inventory and review rules below.

| ID | The system SHALL | Evidence |
|---|---|---|
| C01 | Validate ten fixed roles and 41 explicit manual routes | test_cli |
| C02 | Reject unknown tools, automatic routing and unsafe files | test_inventory, test_behavior |
| C03 | Bind the review to the candidate and trusted manifest | test_cli |
| C04 | Automate routine offline verification without per-role confirmation | test_gates, operator guide |
| C05 | Require explicit inclusion of changed role instructions before testing | test_cli, test_gates |
| C06 | Block invalid inventories, altered trusted inputs or failed verification without override | test_cli, test_gates |
| C07 | Require one final interactive local decision with pause and decline | test_gates, operator guide |
| C08 | Reject stale, competing or expired decisions | test_gates |
| C09 | Keep historical acceptance separate from current authorization | operator status check |
| C10 | Keep specialist advice read-only and project rules local | test_behavior, runner preview and manual picker check |

Local acceptance authorizes no deployment, physical action, external call or Walk transition. The trusted operator controls the account, checkout, runtime, manifest and journal. The manifest is not a signature. Agent instructions do not enforce OS privileges.
